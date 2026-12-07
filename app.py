# this will contain the searching, generation and evaluation if required.
# this also contains the proper memory management using the short term memory (STM) and long term memory (LTM).

# we will make a graph that decides whether we need the rag or not, and if no it generates the answer and if not then in that case
# it will use the rag to retrieve the answer,
# it will use the memory based upon the question user asks
# if the answer is already in the memory then we use it instead of making the new call
# proper management of the chunks, session and long term memory