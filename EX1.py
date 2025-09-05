
from datetime import*
import pytz


tz_INDIA = pytz.timezone('Asia/kolkata')
datetime_INDIA = datetime.now(tz_INDIA)
print ("INDIA time:", datetime_INDIA.strftime("%H:%M:%S"))