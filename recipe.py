from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from bs4 import BeautifulSoup
import requests 

inputSite = input("Input Website Here: \n")

request = requests.get(inputSite)
print(request.text)

""" driver = webdriver.Chrome()
driver.get(inputSite)

title = driver.title
recipeButton = driver.find_element(By.id, "mm-recipes-structured-ingredients__heading_1-0")

ActionChains(driver)\
    .pause(5)\
    .click(recipeButton)\
    
 """