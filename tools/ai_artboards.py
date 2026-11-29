"""Read the private Illustrator data stored inside a PDF-compatible .ai file.

Usage: python tools/ai_artboards.py "source-artwork/05-Thunder/LT Wordmark.ai"
Prints the decompressed size and layer markers; import priv() to search artboard names.
"""
import re,io,zstandard,sys
def priv(path):
    d=open(path,'rb').read()
    keys=sorted(set((int(a),int(b)) for a,b in re.findall(rb'/AIPrivateData(\d+) (\d+) 0 R',d)))
    buf=b''
    for _,n in keys:
        m=re.search(rb'[\r\n]%d 0 obj[\r\n]*<</Length (\d+)>>[\r\n]*stream(\r\n|\n|\r)'%n,d)
        s=m.end(); buf+=d[s:s+int(m.group(1))]
    i=buf.find(b'\x28\xb5\x2f\xfd')
    out=b''; r=zstandard.ZstdDecompressor().stream_reader(io.BytesIO(buf[i:]),read_across_frames=True)
    try:
        while True:
            c=r.read(1<<20)
            if not c: break
            out+=c
    except Exception as e: print('partial',len(out),e,file=sys.stderr)
    return out
if __name__=='__main__':
    o=priv(sys.argv[1]); print(len(o))
    for m in re.finditer(rb'%AI5_BeginLayer\r?\n([^\r\n]*\r?\n){1,2}',o): print(m.group(0)[:200])
    print(set(re.findall(rb'\(([^()]{2,40})\) Ln',o)))
