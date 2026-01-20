# SPDX-License-Identifier: MIT
# pragma version ^0.4.3
my_bool:public(bool) #Just tweak the order of these two and error
number: public(uint256)


@external
def set_number(new_number: uint256):
    self.number = new_number
@external
def set_bool(my_bool: bool):
    self.my_bool=my_bool
@external
def increment():
    self.number += 1

@external
def version() -> uint256:
    return 1