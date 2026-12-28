import json, random, statistics
REGIONS={"Portugal":1.00,"Poland":0.92,"Vietnam":0.78,"China":0.82,"Turkey":0.88}
def generate(n=120, seed=42):
    rng=random.Random(seed); rows=[]
    for i in range(n):
        region=rng.choice(list(REGIONS)); base=rng.uniform(18,42)*REGIONS[region]
        freight=rng.uniform(1.2,6.5); currency=rng.uniform(-0.04,0.06); volume=rng.choice([500,1000,2500,5000])
        discount=0.06 if volume>=2500 else 0.03 if volume>=1000 else 0.0
        unit=round((base+freight)*(1+currency)*(1-discount),2)
        rows.append({"supplier":f"SUP-{i+1:03d}","region":region,"unit_price":unit,"freight":round(freight,2),
          "lead_days":rng.randint(18,85),"quality":round(rng.uniform(0.86,0.995),3),
          "capacity":rng.randint(400,9000),"volume":volume})
    return rows
def score_suppliers(rows):
    prices=[r["unit_price"] for r in rows]; lo,hi=min(prices),max(prices)
    out=[]
    for r in rows:
        price_score=1-(r["unit_price"]-lo)/max(hi-lo,0.01)
        lead_score=max(0,1-r["lead_days"]/100); cap_score=min(1,r["capacity"]/5000)
        score=round(0.45*price_score+0.25*r["quality"]+0.15*lead_score+0.15*cap_score,4)
        out.append({**r,"score":score})
    return sorted(out,key=lambda x:x["score"],reverse=True)
def cost_drivers(rows):
    # Transparent sensitivity: average price change proxies from synthetic fields.
    by_region={}
    for region in REGIONS:
        vals=[r["unit_price"] for r in rows if r["region"]==region]
        if vals: by_region[region]=round(statistics.mean(vals),2)
    freight_share=round(statistics.mean([r["freight"]/r["unit_price"] for r in rows]),4)
    return {"mean_price_by_region":by_region,"freight_share_of_price":freight_share,
            "benchmark_median":round(statistics.median([r["unit_price"] for r in rows]),2)}
def flag_overpriced(rows, threshold=1.15):
    bench=statistics.median([r["unit_price"] for r in rows])
    return [r["supplier"] for r in rows if r["unit_price"]>bench*threshold]
def run():
    rows=generate(); ranked=score_suppliers(rows)
    return {"suppliers":len(rows),"top_supplier":ranked[0],"drivers":cost_drivers(rows),
            "renegotiation_flags":flag_overpriced(rows)[:10]}
if __name__=="__main__": print(json.dumps(run(),indent=2))
