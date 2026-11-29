"""List the colors used on each artboard of an Illustrator (.ai) file.

Usage: python tools/ai_colors.py "source-artwork/04-Storm/Storm Bolt Logo.ai"
Prints one line per artboard: ('rgb', r, g, b) or ('cmyk', c, m, y, k) with a count.
"""
import pikepdf,re,sys,collections
def page_colors(path):
    pdf=pikepdf.open(path)
    res=[]
    for pg in pdf.pages:
        cnt=collections.Counter()
        def walk(contents,resources,depth=0):
            ops=pikepdf.parse_content_stream(contents)
            for operands,op in ops:
                o=str(op)
                if o=='k' and len(operands)==4: cnt[('cmyk',)+tuple(round(float(x)*100) for x in operands)]+=1
                elif o=='rg' and len(operands)==3: cnt[('rgb',)+tuple(round(float(x)*255) for x in operands)]+=1
                elif o=='g' and len(operands)==1: cnt[('gray',round(float(operands[0])*100))]+=1
                elif o in ('sc','scn','SC','SCN') and all(not isinstance(x,pikepdf.Name) for x in operands):
                    v=tuple(float(x) for x in operands)
                    if len(v)==3: cnt[('rgb',)+tuple(round(x*255) for x in v)]+=1
                    elif len(v)==4: cnt[('cmyk',)+tuple(round(x*100) for x in v)]+=1
                    elif len(v)==1: cnt[('gray',round(v[0]*100))]+=1
                elif o=='Do' and depth<4:
                    try:
                        xo=resources.XObject[operands[0]]
                        if xo.get('/Subtype')=='/Form':
                            walk(xo,xo.get('/Resources',resources),depth+1)
                    except Exception as e: pass
        try:
            walk(pg,pg.Resources)
        except Exception as e: cnt[('err',str(e)[:40])]+=1
        res.append(cnt)
    return res
if __name__=='__main__':
    for i,c in enumerate(page_colors(sys.argv[1]),1):
        print(i,dict(c.most_common(8)))
