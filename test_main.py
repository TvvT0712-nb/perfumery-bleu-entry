from main import build_entry, audit, FORMULA, ALCOHOL
def test_totals():
    assert round(sum(g for _,_,g in FORMULA),2)==4.50
    assert round(4.50+ALCOHOL,2)==30.00
def test_entry():
    e=build_entry(); audit(e); assert len(e)<=800
    for stage in ("Top:","Heart:","Base:"): assert stage in e
if __name__=="__main__":
    test_totals(); test_entry(); print("ok")
