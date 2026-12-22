"""US Bikeshare Data Analysis.

Udacity starter project for exploring bikeshare trip data.
Unimplemented analysis steps are identified by TODO comments.
CSV datasets are stored locally and excluded from Git tracking.
"""

import time
import pandas as pd
import numpy as np

SEPARATOR = "-" * 40

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }


def print_execution_time(start_time):
    """Display elapsed execution time and a separator."""
    print("\nThis took %s seconds." % (time.time() - start_time))
    print(SEPARATOR)


def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    # TODO: Prompt for a supported city and validate the user's input.


    # TODO: Request a month from January to June or 'all' to skip filtering.


    # TODO: Request a weekday or 'all' to include every day.


    print(SEPARATOR)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """


    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # TODO: Identify the month with the highest number of trips.


    # TODO: Identify the weekday with the highest number of trips.


    # TODO: Determine the most frequent trip start hour.


    print_execution_time(start_time)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # TODO: Identify the most frequently used departure station.


    # TODO: Identify the most frequently used arrival station.


    # TODO: Identify the most popular start and end station combination.


    print_execution_time(start_time)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # TODO: Calculate the total trip duration in seconds.


    # TODO: Calculate the average trip duration in seconds.


    print_execution_time(start_time)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # TODO: Count the number of trips for each user type.


    # TODO: Count gender values when the dataset contains this column.


    # TODO: Summarize birth years when demographic data is available.


    print_execution_time(start_time)



def display_statistics(df):
    """Run all bikeshare statistics in their original order."""
    time_stats(df)
    station_stats(df)
    trip_duration_stats(df)
    user_stats(df)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        display_statistics(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
