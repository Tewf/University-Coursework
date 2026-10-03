#!/usr/bin/env python3
"""Questions 12-18: train journeys between French cities, and train or plane.

Run from this folder:  python trains_queries.py
Loads trains.csv into Journey objects, then prints the answers to each question.
"""
import csv
from pathlib import Path

from pyDatalog import pyDatalog

# Tunables
TRAINS_CSV = Path(__file__).parent / 'trains.csv'
# Question 15 only: connected() stops looking past this many minutes (see below).
CONNECTED_HORIZON_MINUTES = 400
# Question 18: the lab's rule, train when the fastest route is under 6 hours.
TRAIN_LIMIT_MINUTES = 6 * 60


class Journey(pyDatalog.Mixin):
    """A direct train between two cities; duration in minutes (Question 12)."""

    def __init__(self, departure, arrival, duration):
        super(Journey, self).__init__()
        self.departure = departure
        self.arrival = arrival
        self.duration = duration

    def __repr__(self):
        return f'{self.departure} - {self.arrival} ({self.duration} min)'


def load_journeys(csv_path):
    """Return one Journey per row of the ';'-separated file (Question 13)."""
    with open(csv_path, newline='') as csv_file:
        return [Journey(row['departure'], row['arrival'], int(row['time']))
                for row in csv.DictReader(csv_file, delimiter=';')]


journeys = load_journeys(TRAINS_CSV)

pyDatalog.create_terms('link, connected, path, shortest_path_value, shortest_path, transport')
pyDatalog.create_terms('J, X, Y, Z, T, T1, T2, P, P1, Tr')

# Question 14. A journey J from X to Y taking T is a direct link from X to Y...
link(X, Y, T) <= (Journey.departure[J] == X) & (Journey.arrival[J] == Y) & (Journey.duration[J] == T)
# ...and, trains running both ways, from Y to X as well.
link(X, Y, T) <= (Journey.departure[J] == Y) & (Journey.arrival[J] == X) & (Journey.duration[J] == T)

# Question 15. X and Y are connected in T when a direct link takes T...
connected(X, Y, T) <= link(X, Y, T)
# ...or when X reaches some Z in T1 and Z links to Y in T2, with T = T1 + T2.
# The horizon is what makes this end: the network has cycles (Paris - Lyon -
# Paris, ...), each lap gives a longer T, so without a bound the answers never
# run out. Question 16's path removes the need for it.
connected(X, Y, T) <= connected(X, Z, T1) & link(Z, Y, T2) & (T == T1 + T2) & (T <= CONNECTED_HORIZON_MINUTES)

# Question 16. A direct link from X to Y is a path with no stop in between...
path(X, Y, P, T) <= link(X, Y, T) & (P == [])
# ...and a path from X to Z through P1, followed by a link from Z to Y, is a
# path from X to Y through P1 + [Z], provided no city is visited twice.
path(X, Y, P, T) <= path(X, Z, P1, T1) & link(Z, Y, T2) & (X != Y) & X._not_in(P1) & Y._not_in(P1) & (P == P1 + [Z]) & (T == T1 + T2)

# Question 17. The shortest travel time from X to Y is the least T over its paths.
(shortest_path_value[X, Y] == min_(T, order_by=T)) <= path(X, Y, P, T)
# A shortest path is a path whose time equals that least time.
shortest_path(X, Y, P, T) <= (shortest_path_value[X, Y] == T) & path(X, Y, P, T)

# Question 18. The train when the fastest route is under the limit...
transport(X, Y, Tr) <= (shortest_path_value[X, Y] == T) & (T < TRAIN_LIMIT_MINUTES) & (Tr == 'train')
# ...and the plane otherwise.
transport(X, Y, Tr) <= (shortest_path_value[X, Y] == T) & (T >= TRAIN_LIMIT_MINUTES) & (Tr == 'plane')


if __name__ == '__main__':
    # Questions 12-13
    print(f'Journeys loaded: {len(journeys)}; first: {journeys[0]}\n')
    # Question 14
    print("From Grenoble, link('Grenoble', Y, T):")
    print(link('Grenoble', Y, T))
    print("\nTo Grenoble, link(X, 'Grenoble', T):")
    print(link(X, 'Grenoble', T))
    # Question 15
    print(f"\nconnected('Grenoble', 'Lyon', T), within {CONNECTED_HORIZON_MINUTES} min:")
    print(connected('Grenoble', 'Lyon', T))
    # Question 16
    print("\npath('Grenoble', 'Lyon', P, T):")
    print(path('Grenoble', 'Lyon', P, T))
    print(f"\npaths from Grenoble to Brest: {len(path('Grenoble', 'Brest', P, T))}")
    # Question 17
    print("\nshortest_path_value['Grenoble', 'Lyon'] == T:")
    print(shortest_path_value['Grenoble', 'Lyon'] == T)
    print("\nshortest_path('Grenoble', 'Lyon', P, T):")
    print(shortest_path('Grenoble', 'Lyon', P, T))
    print("\nshortest_path('Nice', 'Brest', P, T):")
    print(shortest_path('Nice', 'Brest', P, T))
    # Question 18
    print("\ntransport('Grenoble', Y, Tr):")
    print(transport('Grenoble', Y, Tr))
