##########################################################
#
#                  Status Codes                          #
#
##########################################################

# Code	Name	                Meaning
# 200	OK	                 Request successful
# 201	Created	             New data created successfully
# 204	No Content	         Successful request, no response body
# 400	Bad Request	         Invalid request
# 401	Unauthorized	     Authentication required or invalid
# 403	Forbidden	         Access denied
# 404	Not Found	         Requested data not found
# 405	Method Not Allowed	 HTTP method not supported
# 409	Conflict	         Duplicate or conflicting data
# 422	Unprocessable Content Validation error
# 429	Too Many Requests	  Too many API requests
# 500	Internal Server Error Unexpected server error
# 502	Bad Gateway	          Invalid upstream server response
# 503	Service Unavailable	  Server temporarily unavailable
# 504	Gateway Timeout	      Server response timeout

from fastapi import FastAPI
from