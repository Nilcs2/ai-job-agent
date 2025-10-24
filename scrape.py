from urllib.request import urlopen
from bs4 import BeautifulSoup

url = 'http://olympus.realpython.org/profiles/aphrodite'
page = urlopen(url)
html = page.read().decode('utf-8')

soup = BeautifulSoup(html, 'html.parser')

# Extract the <h2> tag text
name_tag = soup.find('h2')
if name_tag:
    name = name_tag.text.strip()
    print('Name:', name)  # Output

# Get all text lines split by line breaks and strip whitespace
lines = [line.strip() for line in soup.body.stripped_strings]

fav_animal = None
for line in lines:
    if line.lower().startswith('favorite animal:'):
        fav_animal = line.partition(':')[2].strip()
        break

if fav_animal:
    print('Favorite Animal:', fav_animal)
else:
    print('Favorite Animal not found')

# Similarly, extract other info like 'Hometown:'
hometown = None
for line in lines:
    if line.lower().startswith('hometown:'):
        hometown = line.partition(':')[2].strip()
        break

if hometown:
    print('Hometown:', hometown)
else:
    print('Hometown not found')
