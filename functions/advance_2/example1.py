import re
text="Ali gel python"

text2_numbers ="My codes: 123, 6869,477"


if __name__ == '__main__':

 result = re.search("gel",text,re.IGNORECASE)
 print(result)

 numbers =re.findall(r"\d+", text2_numbers)
 print(numbers)

 words=re.findall(r"\w+",text2_numbers)
 print(words)

 new_words= re.sub(r"\s"," -",text)
 print(new_words)

 emails="rty@gmail.com, cidkel@gmail.coml, 123 @.com,"
 valid_emails = re.findall(r"\S+@\S+", emails)  # Bosluk olmayan karakterler ve @ işareti ile eşleşir demek      \S
 print(valid_emails)