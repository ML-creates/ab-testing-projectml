def clean_data(data):
    """ # this is going to clean raw string data from text files
        # remove the header and convert values to float
    TODO: Implement your "clean_heartrate_data" function from TLAB #1 & #2
    within this module. Note that this code will be *slightly* different
    from your original function.
    """
    cleaned= []
    for value in data [1:]:
        try:
            cleaned.append(float(value))
        except:
            continue # skip any and all bad value
    return cleaned