
three_points_apple = int(input()) * 3
two_points_apple = int(input()) * 2
one_points_apple = int(input())
three_points_banana = int(input()) * 3
two_points_banana = int(input()) * 2
one_points_banana = int(input())

apple = three_points_apple + two_points_apple + one_points_apple
banana = three_points_banana + two_points_banana + one_points_banana

if (apple > banana):
    print('A')
elif (banana > apple):
    print('B')
else:
    print('T')