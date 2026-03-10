#!/usr/bin/env python3
# this is just a generic script to
# plot out the value of an asset over
# time given an average rate of return
# and regular contributions.

# using external json config to define
# contributions and return.

# definitely the best financial planner on the market!
# why use a spreadsheet when you could use python instead, right?
# (* not fiancial advice. your results may differ *)

import os, json, argparse

# allowing config referral via cli arg, for fun
parser = argparse.ArgumentParser(
    description='just an excuse to use argparse')
parser.add_argument('-c', '--config', help='config file')
args = parser.parse_args()

global current_value

if not args.config:
    # use default config if another isn't defined via cli
    working_dir = os.path.dirname(os.path.realpath(__file__))
    config = os.path.join(working_dir, 'config.json')
else:
    # give custom path to config
    config = args.config

def new_monthly_value(current_value, number_of_months):
    # run this for each month for each year
    annual_growth = current_value * average_return
    monthly_growth = annual_growth / number_of_months
    current_value += monthly_contribution + monthly_growth
    return current_value

def new_yearly_value(current_value):
    number_of_months = 12    
    for month in range(number_of_months):
        month += 1
        current_value = new_monthly_value(current_value, number_of_months)
        print(f"-- month {month}: ${round(current_value, 2)}")
    return current_value

with open(config, 'r') as json_file:
    # loading settings from config
    json_data = json.load(json_file)['config_data']
    starting_year = 0
    starting_month = 0
    current_year = starting_year # this will get updated yearly
    starting_value = 10000
    current_value = starting_value # this will get updated monthly    
    average_return = float(json_data['average_return']) / 100
    monthly_contribution = float(json_data['monthly_contribution'])
    years_contributing = int(json_data['years_contributing'])
    for year in range(years_contributing):
        current_year += 1
        current_value = new_yearly_value(current_value)
        print(f"YEAR {current_year}: ${round(current_value, 2)}")