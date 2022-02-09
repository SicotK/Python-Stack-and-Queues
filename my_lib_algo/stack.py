class Stack:
    """
    This is the Stack class. This is where you will be
    implementing your function.
    """

    def __init__(self):
        self.stack = []

    def is_empty(self) -> bool:
        if is_empty(0):
            return True
        else:
            return False
        """
        This function should return True is the queue is
        empty and False if the queue is not empty.
        :return: A boolean
        """
        

    def push(self, e) -> None:
        self.stack.insert(len(self.stack), e)
        return None 
        """
        This function should push an element to the stack.
        :param: e
        :return: None
        """
    

    def pop(self):
        i = self.stack[-1]
        del self.stack[-1]
        return i  
        """
        This function should remove an element from the stack
        :return: The first element of the stack
        """
        
