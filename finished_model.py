from sklearn.preprocessing import LabelEncoder
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LinearRegression


import pandas as pd
import numpy as np

# class dependencies
import joblib


df_3 = pd.read_csv('data/cleaned.csv')
df_all_ingredients = pd.read_csv('data/all_ingredients.csv')

tfid = TfidfVectorizer()
le = LabelEncoder()
X = tfid.fit_transform(df_3['ingredients'])
y = le.fit_transform(df_3['recipes'])

model = joblib.load('model.pkl')

# test the model


# inputting and testing models

def manual_formatting(search_ingredient, df_all_ingredients):
    temp = df_all_ingredients[df_all_ingredients['0'].str.contains(search_ingredient)]

    i = 0
    for ingredients in temp['0']:
        print(f'{i} {ingredients}')
        i += 1

    index = int(input(f'which one did you mean? 0-{len(temp)-1}: '))
    word = temp.iloc[index,0]
    print(temp.iloc[index,0])
    print()
    return word

def input_loop():
    word = ''
    test_string = ''
    while word != 'q':
        word = input('add a word or q to quit: ')
        if word == 'q':
            break
        new_word = manual_formatting(word, df_all_ingredients)
        test_string += new_word + ' '
        print('your string: \n', test_string)
        print()

def show_similar(item):
    temp = df_all_ingredients[df_all_ingredients['0'].str.contains(item)]
    items = dict()

    i = 0
    for ingredients in temp['0']:
        print(f'{i} {ingredients}')
        items[i] = ingredients
        i += 1

    return items


class Predictor:
    def __init__(self, model):
        self.model = model
        pass

    def test_model(self, test_string):
        x_test = tfid.transform([test_string]) # input text
        num = model.predict(x_test)
        result = le.inverse_transform(num)
        return result

if __name__ == '__main__':
    pred = Predictor(model)
    # test = input_loop()
    test = single_input()
    result = pred.test_model(test)
    print(result)