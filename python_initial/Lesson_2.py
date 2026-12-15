from Lesson3 import person_info
#sorted projucts by price
products = [
    {"name": "Product A", "price": 10.99},
    {"name": "Product B", "price": 5.99},
    {"name": "Product C", "price": 15.99},
    {"name": "Product D", "price": 7.99}]
#
def append_product(name, price,my_list=None):
    if my_list is None:
        my_list = []
    my_list.append({"name": name, "price": price})
    return my_list

def toplam_urun_list(name, price,my_list):
    urun= {"name" : name, "price" : price}
    my_list.append(urun)
    return my_list

if __name__ == '__main__':

 sorted_products=sorted(products, key=lambda x:x['name'],reverse=True)
 sorted_products2=sorted(products, key=lambda x:x['price'],reverse=True)
 sorted_products3=sorted(products, key=lambda x:x['price'])
 print(sorted_products)
 print(sorted_products2)
 print(sorted_products3)

yeni_urun_listesi = []
print(toplam_urun_list("Product A",100,yeni_urun_listesi))
print(toplam_urun_list("Product M",200,yeni_urun_listesi))
print(toplam_urun_list("Product T",700,yeni_urun_listesi))
print(toplam_urun_list("Product G",1900,yeni_urun_listesi))
print("Toplam Ürün Listesi:")
print( yeni_urun_listesi)
print("Toplam Ürün Sayis:")
print(len(yeni_urun_listesi))

person1 =person_info("Ali", 30)
print(person1)


