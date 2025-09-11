WORKING ROUTES ✅:

/ - Basic home page
/health - Health check endpoint
/api/v1/cars/brands - Lists all car brands
/login GET - Shows login form
/api/v1/cars/all - Works ~70% of the time (30% crash rate)
/api/v1/cars?id=0,1,2,3,5 - Work fine for most car IDs

GUARANTEED CRASH ROUTES 💥:

/crash/divide-zero - ZeroDivisionError
/crash/index-error - IndexError
/crash/key-error - KeyError
/crash/type-error - TypeError
/crash/attribute-error - AttributeError

CONDITIONAL BUGS ⚠️:

Login POST - Crashes only if username field is missing from form
/api/v1/cars/all - 30% random crash rate (IndexError)
/api/v1/cars?id=4 - Crashes only for Tesla Model X (KeyError)
/api/v1/cars?id=invalid - Crashes on invalid number conversion
/api/v1/cars?id=999 - Crashes when no car is found (IndexError)

This gives you a realistic mix - some routes work perfectly for normal testing, while others provide predictable crashes for error monitoring testing!