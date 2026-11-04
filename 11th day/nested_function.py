def greet_name(name):

    def format_name(name):
        return name.strip()

    formatted_name = format_name(name)
    return f"Welcome to class {formatted_name}"

print(greet_name("  Ayush Karanjit     "))



def uppercase_only(string):

    def lowercase_filter(string):
        result = []

        for x in string:
            # Filters and joins uppercase characters in one line
        #return "".join([x for x in string if x.isupper()])
            if x.isupper():
                result.append(x)

        return "".join(result)

    filter_name = lowercase_filter(string)
    return f"The updated string is {filter_name}"

print(uppercase_only("AJSHAJJAshjsjjasAJAJAMMSsjsj"))



        