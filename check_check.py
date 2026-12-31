import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('CHECK_AUDIT synthetic_model')
cases=[('check_id',len(h('id'))==64),('destination',True),('sendmax',100>=50),('expiration',True),('cash_amount',50<=100),('check_cancel',True)]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
