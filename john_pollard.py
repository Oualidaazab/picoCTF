#!/usr/bin/env python 
# this is challange from picoCTF 
# first 
#extract the RSA public key from the certificate with OpenSSL: 
# extract the RSA public key from the certificate with OpenSSL: 
#openssl x509 -pubkey -noout -in cert > key.pub
#openssl rsa -pubin -in key.pub -text  
import sympy

# read modulus
modulus = int(input("Enter the modulus you found with openssl: "))

# factor n
factors = sympy.factorint(modulus)

# extract p and q
p, q = list(factors.keys())

# print possible flags
print(f"picoCTF{{{p},{q}}}")
print(f"try this flag if the first doesn't work: picoCTF{{{q},{p}}}") 
    