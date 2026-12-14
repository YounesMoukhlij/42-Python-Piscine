from array2D import slice_me
family = [[1.80, 78.4],
          [2.15, 102.7],
          [2.10, 98.5],
          [1.88, 75.2]]
print(slice_me(family, 0, 3))
print(slice_me(family, 1, -1))

# Error: Not a list
slice_me((1, 2, 3), 0, 1)  # TypeError: family must be a list

# # Error: Inner element not a list
slice_me([[1, 2], 3, [4, 5]], 0, 1)  # TypeError: all elements must be lists

# # Error: Different sizes
# ValueError: all inner lists must have the same length
slice_me([[1, 2, 3], [4, 5]], 0, 1)

# # Works correctly
print(slice_me([[1, 2, 3], [4, 5, 6]], 0, 1))  # Returns [[1, 2, 3]]
