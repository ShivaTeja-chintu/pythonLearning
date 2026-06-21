# here we are going to learn Inner Function in python 

#An inner function (or nested function) is simply a function defined inside another function.

# def outer():
#     print("outer function")
#     def inner(num):
#         print("inner function",num)
#     return inner 
    
# somthing = outer()
# somthing()

#-------------------------------------------------------------

''' use case '''
# Fake conversation data
conversations = [
    {"id": 1, "queue": "Sales", "customer": "John"},
    {"id": 2, "queue": "Support", "customer": "Alice"},
    {"id": 3, "queue": "Sales", "customer": "Bob"},
    {"id": 4, "queue": "Billing", "customer": "David"},
    {"id": 5, "queue": "Support", "customer": "Emma"},
]

# def queue_Filter(queueName): #outer function
#     def conversationFilter(conv):
#         if conv['queue'] == queueName:
#             return conv
#     return conversationFilter

# sales_filter = queue_Filter("Sales")
# support_filter = queue_Filter("Support")

# sales_conversations_list = list(filter(sales_filter,conversations))
# support_conversations_list = list(filter(support_filter,conversations))

# print(f"Sales Conversations are {sales_conversations_list} \nSupport Conversations are {support_conversations_list}")


# using lamdda 
# def filter_queue(queueName,filterIteam):
#     filtered = list(filter(lambda conv: conv[filterIteam] == queueName ,conversations))
#     return filtered

# print(filter_queue("Sales",'queue'))

#without lambda and filter function 
def filter_queue(conversations, field, value):
    return [conv for conv in conversations if conv[field] == value]

print(filter_queue(conversations,'queue','Sales'))
print(filter_queue(conversations,'queue','Support'))