"""Create a minimal, valid-structure OFD sample (ZIP + XML parts)."""
import zipfile, sys
OFD_XML='''<?xml version="1.0" encoding="UTF-8"?>
<ofd:OFD xmlns:ofd="http://www.ofdspec.org/2016" DocType="OFD" Version="1.0">
  <ofd:DocBody><ofd:DocInfo><ofd:Title>Sample OFD</ofd:Title><ofd:Author>DocEase Toolkit</ofd:Author></ofd:DocInfo>
  <ofd:DocRoot>Doc_0/Document.xml</ofd:DocRoot></ofd:DocBody>
</ofd:OFD>
'''
DOC_XML='''<?xml version="1.0" encoding="UTF-8"?>
<ofd:Document xmlns:ofd="http://www.ofdspec.org/2016">
  <ofd:CommonData><ofd:PageArea><ofd:PhysicalBox>0 0 210 297</ofd:PhysicalBox></ofd:PageArea></ofd:CommonData>
  <ofd:Pages><ofd:Page ID="1" BaseLoc="Pages/Page_0/Content.xml"/></ofd:Pages>
</ofd:Document>
'''
PAGE_XML='''<?xml version="1.0" encoding="UTF-8"?>
<ofd:Page xmlns:ofd="http://www.ofdspec.org/2016">
  <ofd:Area><ofd:PhysicalBox>0 0 210 297</ofd:PhysicalBox></ofd:Area>
  <ofd:Content><ofd:Layer ID="1"><ofd:TextObject ID="2" Boundary="20 20 170 10">
  <ofd:TextCode X="0" Y="8">Hello OFD / 你好，OFD</ofd:TextCode>
  </ofd:TextObject></ofd:Layer></ofd:Content>
</ofd:Page>
'''
def make(path="sample.ofd"):
    with zipfile.ZipFile(path,"w",zipfile.ZIP_DEFLATED) as z:
        z.writestr("OFD.xml",OFD_XML)
        z.writestr("Doc_0/Document.xml",DOC_XML)
        z.writestr("Doc_0/Pages/Page_0/Content.xml",PAGE_XML)
    return path
if __name__=="__main__":
    print(make(sys.argv[1] if len(sys.argv)>1 else "sample.ofd"))
