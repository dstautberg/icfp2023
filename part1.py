# Example Problem: As an example, here is an input of a sample problem,
# containing three musicians and three attendees. The band consists of two different
# instruments, with identifiers 0 and 1.

# {
#   " room_width ": 2000,
#   " room_height ": 5000,
#   " stage_width ": 1000,
#   " stage_height ": 200,
#   " stage_bottom_left ": [
#     500,
#     0
#   ],
#   " musicians ": [
#     0,
#     1,
#     0
#   ],
#   " attendees ": [
#     {
#       " x ": 100,
#       " y ": 500,
#       " tastes ": [
#         1000,
#         -1000
#       ]
#     },
#     {
#       " x ": 200,
#       " y ": 1000,
#       " tastes ": [
#         200,
#         200
#       ]
#     },
#     {
#       " x ": 1100,
#       " y ": 800,
#       " tastes ": [
#         800,
#         1500
#       ]
#     }
#   ]
# }

# An example solution would be the following:
#
# {
#   "placements": [
#     {
#       " x ": 590,
#       " y ": 10
#     },
#     {
#       " x ": 1100,
#       " y ": 100
#     },
#     {
#       " x ": 1100,
#       " y ": 150
#     }
#   ]
# }

import json, math

def distance(x1, y1, x2, y2):
  return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

# https://en.wikipedia.org/wiki/Distance_from_a_point_to_a_line#Line_defined_by_two_points
def distance_from_point_to_line(x1, y1, x2, y2, x3, y3):
  # print(x1, y1, x2, y2, x3, y3)
  numerator = math.fabs(((x2 - x1) * (y1 - y3)) - ((x1 - x3) * (y2 - y1)))
  # print("(x2 - x1) * (y1 - y3):", (x2 - x1) * (y1 - y3))
  # print("(x1 - x3) * (y2 - y1):", (x1 - x3) * (y2 - y1))
  # print(numerator)
  denominator = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
  # print(denominator)
  # print(numerator / denominator)
  return numerator / denominator

def pick_spot(musicians, musician_index, musician_spots, stage_width, stage_height, stage_bottom_left_x, stage_bottom_left_y, attendees):
  # TODO: just pick the first musician for now
  for x in range(stage_width):
    for y in range(stage_height):
      spot = [x + stage_bottom_left_x, y + stage_bottom_left_y]
      for attendee_index in range(len(attendees)):
        score = score(musicians, musician_index, musician_spots[-1], attendees, attendee_index)
  
  musician_spots = [0, 0]
  print("musician_spots:", musician_spots)
  return musician_spots

def score(musicians, musician_index, spot, attendees, attendee_index):
  # calculate impact on attendee
  # TODO: check if the line to the attendee is blocked by another musician (within radius of 5)
  score = 0
  print(f"musicians[{musician_index}]: {musicians[musician_index]}")
  print(f"attendees[{attendee_index}]: {attendees[attendee_index]}")
  d = distance(attendees[attendee_index][' x '], attendees[attendee_index][' y '], spot[0], spot[1])
  taste = attendees[attendee_index][' tastes '][musician_index]
  score = (1_000_000 * taste) / (d ** 2)
  
  print("score:", score)
  return score

def run():
  input = json.loads(open("icfp2023/part1-sample.json").read())  
  # input = json.loads(open("icfp2023/part1-problem01.json").read())  
  print("input:", input)

  room_width = input[" room_width "]
  room_height = input[" room_height "]
  stage_width = input[" stage_width "]
  stage_height = input[" stage_height "]
  stage_bottom_left_x = input[" stage_bottom_left "][0]
  stage_bottom_left_y = input[" stage_bottom_left "][1]
  musicians = input[" musicians "]
  attendees = input[" attendees "]

  # Figure out placement of musicians
  total_score, musician_spots = 0, []
  for musician_index in range(len(musicians)):
    # I need to pick coordinates for the musician, making sure that each one has a clear radius of 10 from all other musicians
    spot = pick_spot(musicians, musician_index, musician_spots, stage_width, stage_height, stage_bottom_left_x, stage_bottom_left_y, attendees)
    musician_spots.append(spot)
    # for attendee_index in range(len(attendees)):
      # [
      #   {' x ': 100, '0 y ': 500, ' tastes ': [1000, -1000]}, 
      #   {' x ': 200, ' y ': 1000, ' tastes ': [200, 200]}, 
      #   {' x ': 1100, ' y ': 800, ' tastes ': [800, 1500]
      # ]
      # total_score += score(musicians, musician_index, musician_spots[-1], attendees, attendee_index)

def assert_equal(a, b):
  if a != b:
    raise Exception(f"{a} != {b}")
  else:
    print(f"{a} == {b}")

def run_tests():
  assert_equal(distance(0, 0, 0, 1), 1)
  assert_equal(distance(0, 0, 1, 0), 1)
  assert_equal(distance(0, 0, 0, 5), 5)
  assert_equal(distance(0, 0, 5, 0), 5)
  assert_equal(distance(0, 0, 2, 2), 2.8284271247461903)

  d = distance_from_point_to_line(0, 0, 0, 5, 3, 3)
  assert_equal(d, 3)
  d = distance_from_point_to_line(0, 0, 0, 5, -3, 3)
  assert_equal(d, 3)
  