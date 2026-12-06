### Reverse a stack using recursion

## Approach-1: reverse using an auxilarry space to insert at bottom of the stack

def reverse_st_1(stack):
    ## base case
    if len(stack) <= 1:
        return stack


    top = stack.pop()

    reverse_st_1(stack) ## trust (leap of faith) -> it will reverse the remaining stack

    ## insert top to the bottom of the stack
    temp = []

    while stack:
        temp.append(stack.pop())

    stack.append(top)

    while temp:
        stack.append(temp.pop())

    return stack


## Approach-2: reverse using O(1) auxillary space (use recursion to insert to the bottom of stack)

def reverse_st_2(st):
        ## base case
    if len(st) <= 1:
        return st


    top = st.pop()

    reverse_st_2(st) ## trust (leap of faith) -> it will reverse the remaining stack

    ## insert to bottom of stack using recursion
    insert_stack_bottom(st, top)

    return st

def insert_stack_bottom(stack, elem):
    ## base_case
    if not stack:
        stack.append(elem)
        return stack


    top = stack.pop()

    insert_stack_bottom(stack, elem) ## trust -> it will insert elem to the remaining stack

    stack.append(top)

    return stack








if __name__ == "__main__":

    st = [1, 2, 3]

    print(f"Reversed stack {st} with reverse_st_1(st): {reverse_st_1(st)}\n")

    st2 = [1, 2, 3, 4, 6]

    print(f"Reversed stack {st2} with reverse_st_2(st2): {reverse_st_2(st2)}")
