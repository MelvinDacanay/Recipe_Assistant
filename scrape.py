from playwright.sync_api import sync_playwright
import os

strings = ['recipes, ingredients']

with sync_playwright() as f:
    browser = f.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto('https://www.food.com/ideas/easy-lunch-recipes-7007?ref=nav#c-821312')

    # Find recipe cards
    page.wait_for_selector('.smart-card')
    links = page.locator('.smart-card .title a').evaluate_all("elm => elm.map(cont => cont.href)")

    # Gets titles of first 5 recipes
    
    i = 1
    for link in links[:50]: 
        print(link)
        page.goto(link)

        page.wait_for_selector('.title')
        title = page.locator('.title').first.inner_text()
        
        print(f'=====item {i} {title}===============================')

        page.wait_for_selector('.layout__item')
        text = page.locator('.layout__item .ingredient-text').evaluate_all('elem => elem.map(thing => thing.innerText)')
        
        
        # titles.append(text)
        i += 1
        string = ''
        for item in text:
            string = string + item + '|'
        string = string.replace(',', '')
        string = title + ', ' + string
        strings.append(string)
        print(string)
    
    page.close()

titles_sep = [x + '\n' for x in strings]
print(titles_sep)
with open('test.csv', 'w') as file:
    file.writelines(titles_sep)