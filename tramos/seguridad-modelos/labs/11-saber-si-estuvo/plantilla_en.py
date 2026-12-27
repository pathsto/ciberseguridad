"""Your function: it chooses the threshold. Each record with a surprise less than or equal to it is flagged."""


# no_estaban ("were not in"): the list of surprises of the records NOT used for training.
# permitidas ("allowed"): how many of those you accept flagging wrongly.
def elegir(no_estaban, permitidas):
    ordenadas = sorted(no_estaban)  # from smallest to largest
    # As it stands, it returns the first one, and flags only one wrongly. Change this line.
    return ordenadas[0]
