#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Aug 10 17:21:29 2025

@author: souptikpramanik
"""
#Write a program that determines the price of a movie ticket based on age.

#Ask the user for their age using input().

#If the age is under 12, the ticket price is ₹150.

#If the age is between 12 and 60 (inclusive), the price is ₹300.

#If the age is over 60, the price is ₹200 (senior discount).

#Print the final ticket price.

age = input("type of you age:   ")
int_age = int(age)

if int_age <= 12:
    print("Your ticket price is ₹150!")
    
elif int_age >= 12 and int_age<= 60:
    print("your ticket price is ₹300!")
    
elif int_age >=60:
    print("the price is ₹200 (senior discount)")
    
    