from urllib import request

# print(dir(request))

# we use urlopen() to open the url to view the data in the url. It is similar to opening files in python

# my learnings

# 1) urlopen() is used to open the url and view the data 
# 2) this will return a resp object 
# 3) resp object contains data, status code and much more

try:
    resp = request.urlopen("https://api.github.com/users/Vedhanth123/events")

    print(resp.status)

except Exception as e:
    print(e)