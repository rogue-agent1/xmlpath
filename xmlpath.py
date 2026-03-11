#!/usr/bin/env python3
"""xmlpath - Extract values from XML with path. Zero deps."""
import sys,xml.etree.ElementTree as ET
def main():
    if len(sys.argv)<2:print('Usage: xmlpath.py <xpath> [file]');sys.exit(1)
    path=sys.argv[1]
    src=sys.argv[2] if len(sys.argv)>2 else '/dev/stdin'
    tree=ET.parse(src)
    for elem in tree.findall(path):
        if elem.text:print(elem.text.strip())
        elif elem.attrib:print(dict(elem.attrib))
if __name__=='__main__':main()
