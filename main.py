from ga4measurementprotocol import Ga4mp

'''
event_type and event_parameters description: https://support.google.com/analytics/answer/9267735
'''
#TODO: later we'll remove developer testing credentials
# Nate's credentials
# MEASUREMENT_ID = 'G-XXXXXXXXXX'
# API_SECRET = 'YOUR_API_SECRET'
# CLIENT_ID = 'YOUR_OAUTH_CLIENT_ID.apps.googleusercontent.com'

# Ruslan's credentials
MEASUREMENT_ID = 'G-XXXXXXXXXX'
API_SECRET = 'YOUR_API_SECRET'
CLIENT_ID = 'YOUR_OAUTH_CLIENT_ID.apps.googleusercontent.com'

if __name__ == '__main__':

    event_type = 'new_custom_event'
    event_parameters = {'cd1': 'a parameter', 'cd2': 'another parameter'}

    # event_type = 'sign_up'
    # event_parameters ={'method': 'test_value'}

    ga = Ga4mp(measurement_id = MEASUREMENT_ID, api_secret = API_SECRET, client_id=CLIENT_ID)

    for _ in range(10):
        # ga.add_event(event_type + str(i+100), event_parameters)
        ga.add_event(event_type, event_parameters)

    ga.send_hit()













