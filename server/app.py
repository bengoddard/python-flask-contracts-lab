#!/usr/bin/env python3

from flask import Flask, request, current_app, g, make_response

contracts = [{"id": 1, "contract_information": "This contract is for John and building a shed"},{"id": 2, "contract_information": "This contract is for a deck for a buisiness"},{"id": 3, "contract_information": "This contract is to confirm ownership of this car"}]
customers = ["bob","bill","john","sarah"]
app = Flask(__name__)

@app.route('/contract/<int:id>')
def contractor(id):
    try:
        object = next(contract for contract in contracts if contract['id'] == id)
        response = object['contract_information']
        success_code = 200
        headers = {}
        return make_response(response, success_code, headers)
    except StopIteration:
        status_code = 404
        response = ''
        headers = {}
        return make_response(response, status_code, headers)



@app.route('/customer/<customer_name>')
def customer(customer_name):
    if customer_name in customers:
        success_code = 204
        response = ' '
        headers = {}
        return make_response(response, success_code, headers)
    else:
        status_code = 404
        response = ''
        headers = {}
        return make_response(response, status_code, headers)

if __name__ == '__main__':
    app.run(port=5555, debug=True)
