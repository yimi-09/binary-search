#binary search

wlist = [2, 5, 9, 11, 14, 16, 21, 24, 27, 30, 32]

found = False
searchTerm = 24

first = 0
last =len(wlist) - 1

while (found == False and last >= first):

    mid = (first + last) // 2

    if (searchTerm == wlist[mid]):

        found = True
        break

    elif(searchTerm > wlist[mid]):

            first = mid + 1

    else:
        last = mid - 1


if (found):
    print(f'found data item')
else:
    print(f'not found data item')
