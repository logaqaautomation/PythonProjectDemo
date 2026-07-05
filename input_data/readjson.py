import json
a = '{"name":"loganahtan"}'
print(a)
print(type(a))

print("-"*10)


test_data = json.loads(a)

print (test_data)
print(type(test_data))

print("-"*10)

json_input = '''
{
    "cityname": "Bangalore",
    "pincode":56006,
    "hasBeach":false,
    "NumberProperRoad":null
}
'''

test_data = json.loads(json_input)

for key in test_data:
    print(key,test_data[key])

print("-"*20)

test_data = json.load(open('json_input.json'))
for key in test_data:
    print(key,test_data[key])

print("-"*20)

print(test_data['cityname'])