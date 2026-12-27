import os
import csv

f = open('shopee_sell_item_v1.csv', 'w', encoding='utf-8')
writer = csv.writer(f)

header = ['name', 'category', 'price', 'historical_sold', 'shop_location', 'cmt_count', 'one_star_rating', 'two_star_rating', 'three_star_rating',
            'four_star_rating', 'five_star_rating']
writer.writerow(header)

path = "./data_08102022"
os.chdir(path)

list_file = []

for file in os.listdir():
   if file.endswith('.txt'):
      # Create the filepath of particular file
      file_path =f"{path}/{file}"
      list_file.append(file_path)

def get_item_info(item_split_text):
    result_item = {}
    for i in range(len(item_split_text)):
        # get name
        if '"name"' in item_split_text[i]:
            if "name" in result_item:
                continue
            else:
                if item_split_text[i].split(":")[1] != '[{"name"':
                    result_item["name"] = item_split_text[i].split(":")[1].replace('"', '')
        # get price
        elif '"price_min"' in item_split_text[i]:
            min_price = int(item_split_text[i].split(":")[1][:-5:])
        elif '"price_max"' in item_split_text[i]:
            max_price = int(item_split_text[i].split(":")[1][:-5:])
            result_item["price"] = (min_price+max_price)/2
        
        # historical sold
        elif  '"historical_sold"' in item_split_text[i]:
            result_item["historical_sold"] = int(item_split_text[i].split(":")[1])
        
        # shop_location
        elif '"shop_location"' in item_split_text[i]:
            result_item["shop_location"] = item_split_text[i].split(":")[1].replace('"', '')
        
        # cmt_count
        elif '"cmt_count"' in item_split_text[i]:
            result_item["cmt_count"] = int(item_split_text[i].split(":")[1])
        
        # rating_star
        elif '"rating_count"' in item_split_text[i]:
            result_item["one_star_rating"] = int(item_split_text[i+1])
            result_item["two_star_rating"] = int(item_split_text[i+2])
            result_item["three_star_rating"] = int(item_split_text[i+3])
            result_item["four_star_rating"] = int(item_split_text[i+4])
            result_item["five_star_rating"] = int(item_split_text[i+5].replace(']',''))
    return result_item
    
os.chdir("..")
for file_path in list_file:
    category = os.path.basename(file_path).split('/')[-1].replace(".txt","")
    ff = open(file_path, "r", encoding='utf-8')
    raw_text = ff.read()
    item_list = raw_text.strip().split("item_basic")
    for item in item_list:
        item_data = get_item_info(item.split(","))
        if bool(item_data)==False:
            continue
        data = [
            item_data["name"], category, item_data["price"], item_data["historical_sold"], 
            item_data["shop_location"], item_data["cmt_count"], item_data["one_star_rating"],
            item_data["two_star_rating"], item_data["three_star_rating"], item_data["four_star_rating"], item_data["five_star_rating"]
        ]
        writer.writerow(data)
