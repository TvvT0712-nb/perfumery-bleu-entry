"""Independent formula audit for Kitchen Bleu."""
from main import FORMULA, ALCOHOL, build_entry
def verify():
    by_stage={}
    for stage,name,grams in FORMULA: by_stage[stage]=by_stage.get(stage,0)+grams
    assert round(by_stage['top'],2)==0.95
    assert round(by_stage['heart'],2)==1.35
    assert round(by_stage['base'],2)==2.20
    assert round(sum(by_stage.values())+ALCOHOL,2)==30.00
    assert '30.00 g' in build_entry()
    return by_stage
if __name__=='__main__': print(verify())
