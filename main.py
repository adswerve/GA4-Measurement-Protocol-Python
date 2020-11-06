import requests
import sys
import json
import retrying
from ga4measurementprotocol import Ga4mp


'''
event_type and event_parameters description: https://support.google.com/analytics/answer/9267735
'''

# URL = 'https://www.google-analytics.com/mp/collect'
# MEASUREMENT_ID = 'G-XXXXXXXXXX'
# API_SECRET = 'YOUR_API_SECRET'
# CLIENT_ID = 'YOUR_OAUTH_CLIENT_ID.apps.googleusercontent.com'

if __name__ == '__main__':

    event_type = 'new_custom_event'
    event_parameters = {'cd1': 'a parameter', 'cd2': 'another parameter'}
    ga = Ga4mp(measurement_id = 'G-XXXXXXXXXX', api_secret = 'YOUR_API_SECRET', client_id='YOUR_OAUTH_CLIENT_ID.apps.googleusercontent.com')

    for _ in range(23):
        ga.add_event(event_type, event_parameters)

    ga.send_hit()














