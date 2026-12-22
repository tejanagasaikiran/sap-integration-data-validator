def validate(rows):
 issues=[]
 for i,r in enumerate(rows,2):
  for f in ("material","plant","currency","valid_from"):
   if not str(r.get(f,"")).strip(): issues.append(f"Row {i}: missing {f}")
  if r.get("currency") not in ("GBP","EUR","USD","DKK","AED"): issues.append(f"Row {i}: unsupported currency")
 return issues
if __name__=="__main__": print(validate([{"material":"M1","plant":"1000","currency":"GBP","valid_from":"2026-01-01"}]))
