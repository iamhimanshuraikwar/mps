import re
with open('c:/Users/Himanshu Raikwar/Downloads/MPS Client/MPS/8slides/v1.html', encoding='utf-8') as f:
    html = f.read()
slides = re.findall(r'<section class="slide.*?</section>', html, re.DOTALL)
print(f"Total slides: {len(slides)}")
for i, s in enumerate(slides):
    print(f"Slide {i+1} length: {len(s)}")
