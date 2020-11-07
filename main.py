# import requests
# import sys
# import json
# import retrying
from ga4measurementprotocol import Ga4mp

#TODO: remove not used imports?

'''
event_type and event_parameters description: https://support.google.com/analytics/answer/9267735
'''
#TODO: remove developer testing credentials later
# Nate's credentials
# URL = 'https://www.google-analytics.com/mp/collect'
# MEASUREMENT_ID = 'G-XXXXXXXXXX'
# API_SECRET = 'YOUR_API_SECRET'
# CLIENT_ID = 'YOUR_OAUTH_CLIENT_ID.apps.googleusercontent.com'

# Ruslan's credentials
# URL = 'https://www.google-analytics.com/mp/collect'
MEASUREMENT_ID = 'G-XXXXXXXXXX'
API_SECRET = 'YOUR_API_SECRET'
CLIENT_ID = 'YOUR_OAUTH_CLIENT_ID.apps.googleusercontent.com'

if __name__ == '__main__':

    event_type = 'new_custom_event'
    event_parameters = {'cd1': 'a parameter', 'cd2': 'another parameter'}
    ga = Ga4mp(measurement_id = MEASUREMENT_ID, api_secret = API_SECRET, client_id=CLIENT_ID)

    for _ in range(20):
        ga.add_event(event_type, event_parameters)

    ga.send_hit()













