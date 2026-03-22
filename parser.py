import xml.etree.ElementTree as ET

# load XML file 

tree = ET.parse("docs.xml")
root = tree.getroot()

print("Documentation Sections: \n")

# Loop through sections
for section in root.findall("section"):
  title = section.find("title").text
  content = section.find("content").text

  print(f"Title: {title}")
  print(f"Content : {content}")

  print("-" * 40)

