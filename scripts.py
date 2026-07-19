import django 
import os 
os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
django.setup()
import  pandas as pd 

import csv 
cav_file_path = 'flipkart_com-ecommerce_sample.csv'

with open(csv_file_path, mode='r', encoding='utf-8') as file:
    reader = csv.reader(file)

    for row in reader:
        try:
            product_name = row['product_name']
            product_image = eval(row['product_image'])[0]
            description = row['description']
            category = row['product_category_tree'].lstrip('>>')[0].split('[]"')
            price = row['product_price']


            print(
                product_image,
                product_name,
                description,
                category,
                price,
            )

            # time.sleep(1)


            # create or update product

            Products.objects.update_or_create(

                name=product_name,

                defaults={
                    'product_image': product_image,
                    'description' : description,
                    'category' : category,
                    'price' : price 
                }

             )
        except Exception as e:
            print(a)
print(" Products imported successfully")

           
            
            
    


