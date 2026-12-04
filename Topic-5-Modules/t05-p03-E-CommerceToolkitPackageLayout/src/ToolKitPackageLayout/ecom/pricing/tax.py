# Calculates GST tax for a given amount.
# The default GST rate is 18%.

def gst(amount, gst_rate=0.18):
    return amount * gst_rate