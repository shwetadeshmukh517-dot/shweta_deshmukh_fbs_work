#write a program to convert days into year,weeks into days

num=4327

year =num//365             #11
remaining_days=num%365     #312

days=num*7                 #30289
remaining =num%7           #1

print(f'year:{year},remaininng_days:{remaining_days},days:{days},remaining:{remaining}.')

