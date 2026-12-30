import json
import csv

import pytest

# @pytest.mark.dh
def test_jsonHandling():
    with open('data\\creds.json') as data:
        finalData = json.load(data)
        print(finalData["password"])

@pytest.mark.dh
def test_csvHandling():
    with open('data\\credentails.csv') as data:
        finalData = csv.DictReader(data)
        l1 = []
        for i in finalData:
            l1.append(i)

        print(l1)