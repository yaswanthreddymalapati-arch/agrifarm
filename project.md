========================================================

AGRIFARM PLATFORM

AI-BASED FARMER E-COMMERCE + DISEASE DETECTION SYSTEM

========================================================



PROJECT GOAL

\------------



Build a platform where farmers can:



1\. Register/Login

2\. Buy Fertilizers

3\. Buy Pesticides

4\. Home Delivery

5\. Upload Crop Images

6\. Detect Plant Diseases using AI

7\. Get Expert Review

8\. Get Product Recommendations

9\. Track Orders

10\. Receive Weather Alerts



========================================================

TECHNOLOGY STACK

========================================================



FRONTEND

\--------

Next.js

React.js

Tailwind CSS

Axios

Redux Toolkit



Purpose:

\- User Interface

\- Product Pages

\- Cart

\- Checkout

\- Admin Dashboard



\--------------------------------------------------------



BACKEND

\-------

Node.js

Express.js

JWT

Bcrypt

Multer



Purpose:

\- Authentication

\- Products API

\- Cart API

\- Orders API

\- Payment API

\- AI Integration



\--------------------------------------------------------



DATABASE

\--------

MySQL



Purpose:

\- Store Users

\- Store Products

\- Store Orders

\- Store Disease Reports

\- Store Experts



\--------------------------------------------------------



AI SERVICE

\----------

Python

FastAPI

TensorFlow

OpenCV

Pillow



Purpose:

\- Image Upload

\- Disease Prediction

\- Confidence Score

\- Recommendations



\--------------------------------------------------------



DEVOPS

\-------

Git

GitHub

Docker

Docker Compose

Jenkins

Kubernetes

Nginx



Purpose:

\- Deployment

\- Containerization

\- CI/CD

\- Scaling



========================================================

PROJECT ARCHITECTURE

========================================================



&#x20;               FARMER



&#x20;                  |



&#x20;                  V



\--------------------------------------------------



&#x20;           NEXT.JS FRONTEND



\--------------------------------------------------



&#x20;                  |



&#x20;                  V



\--------------------------------------------------



&#x20;            NODEJS BACKEND



\--------------------------------------------------



&#x20;         /            |             \\



&#x20;        /             |              \\



&#x20;       V              V               V



&#x20;    MYSQL       AI SERVICE        RAZORPAY



&#x20;                 FASTAPI



&#x20;                    |



&#x20;                    V



&#x20;              TENSORFLOW



&#x20;                    |



&#x20;                    V



&#x20;            DISEASE RESULT



========================================================

FOLDER STRUCTURE

========================================================



agrifarm-platform/



│



├── frontend/



├── backend/



├── ai-service/



├── database/



├── docker/



├── k8s/



├── jenkins/



├── docs/



├── scripts/



└── README.md



========================================================

FRONTEND STRUCTURE

========================================================



frontend/src/



├── app



│   ├── page.jsx



│   ├── login



│   ├── register



│   ├── products



│   ├── cart



│   ├── checkout



│   ├── profile



│   ├── disease-scan



│   └── admin



│



├── components



│   ├── Navbar

│   ├── Footer

│   ├── ProductCard

│   ├── CropUpload

│   └── WeatherCard



│



├── services



│   ├── authService

│   ├── productService

│   ├── orderService

│   └── aiService



========================================================

BACKEND STRUCTURE

========================================================



backend/



├── config

│   └── db.js



├── controllers

│   ├── authController

│   ├── productController

│   ├── cartController

│   ├── orderController

│   └── diseaseController



├── routes

│   ├── authRoutes

│   ├── productRoutes

│   ├── cartRoutes

│   ├── orderRoutes

│   └── diseaseRoutes



├── middleware

│   ├── authMiddleware

│   └── errorHandler



├── uploads



├── server.js



└── .env



========================================================

AI STRUCTURE

========================================================



ai-service/



├── model

│   └── crop\_model.h5



├── uploads



├── predictions



├── services

│   └── predictor.py



├── app.py



└── requirements.txt



========================================================

DATABASE TABLES

========================================================



1\. USERS

\---------



id

name

mobile

password

role

created\_at



role values:



farmer

expert

admin



\--------------------------------------------------------



2\. PRODUCTS

\------------



id

name

category

price

stock

description

image\_url



\--------------------------------------------------------



3\. CART

\--------



id

user\_id

product\_id

quantity



\--------------------------------------------------------



4\. ORDERS

\----------



id

user\_id

total\_amount

status

address

created\_at



status:



Placed

Packed

Shipped

OutForDelivery

Delivered



\--------------------------------------------------------



5\. ORDER\_ITEMS

\---------------



id

order\_id

product\_id

quantity

price



\--------------------------------------------------------



6\. DISEASE\_REPORTS

\------------------



id

farmer\_id

image\_name

crop\_name

disease\_name

confidence

recommendation

expert\_review

created\_at



\--------------------------------------------------------



7\. EXPERTS

\-----------



id

name

specialization

contact



\--------------------------------------------------------



8\. PAYMENTS

\------------



id

order\_id

payment\_id

amount

status



========================================================

USER WORKFLOW

========================================================



Farmer Registers

&#x20;       |

Login

&#x20;       |

Browse Products

&#x20;       |

Add To Cart

&#x20;       |

Checkout

&#x20;       |

Payment

&#x20;       |

Order Created

&#x20;       |

Delivery Tracking

&#x20;       |

Delivered



========================================================

AI WORKFLOW

========================================================



Farmer Uploads Crop Image

&#x20;            |

&#x20;            V



Image Sent To FastAPI

&#x20;            |

&#x20;            V



TensorFlow Model Analysis

&#x20;            |

&#x20;            V



Disease Detection

&#x20;            |

&#x20;            V



Confidence Score Generated

&#x20;            |

&#x20;            V



Store Report In Database

&#x20;            |

&#x20;            V



Expert Review

&#x20;            |

&#x20;            V



Approved Recommendation

&#x20;            |

&#x20;            V



Show Suggested Products

&#x20;            |

&#x20;            V



Add To Cart



========================================================

SAFETY WORKFLOW

========================================================



Upload Image

&#x20;     |

AI Prediction

&#x20;     |

Confidence Check



IF > 90%

&#x20;     |

Show Recommendation



IF < 90%

&#x20;     |

Require Expert Review



Always Display:



WARNING:



AI diagnosis is preliminary.



Consult agricultural experts before

applying pesticides.



Read dosage instructions.



Follow local regulations.



========================================================

API LIST

========================================================



AUTH

\-----



POST /api/auth/register



POST /api/auth/login



GET /api/auth/profile



\--------------------------------------------------------



PRODUCTS

\--------



GET /api/products



GET /api/products/:id



POST /api/products



PUT /api/products/:id



DELETE /api/products/:id



\--------------------------------------------------------



CART

\----



POST /api/cart/add



GET /api/cart



DELETE /api/cart/:id



\--------------------------------------------------------



ORDERS

\------



POST /api/orders



GET /api/orders



GET /api/orders/:id



\--------------------------------------------------------



AI

\--



POST /predict



GET /reports



PUT /reports/:id/review



========================================================

PAYMENT FLOW

========================================================



Products

&#x20;   |

Add Cart

&#x20;   |

Checkout

&#x20;   |

Razorpay

&#x20;   |

Payment Success

&#x20;   |

Create Order

&#x20;   |

Send Notification



========================================================

DEVOPS FLOW

========================================================



Developer

&#x20;    |

Git Push

&#x20;    |

GitHub

&#x20;    |

Jenkins

&#x20;    |

Build

&#x20;    |

Test

&#x20;    |

Docker Build

&#x20;    |

Push Image

&#x20;    |

Kubernetes Deployment

&#x20;    |

Production



========================================================

DOCKER CONTAINERS

========================================================



1\. Frontend Container

2\. Backend Container

3\. AI Service Container

4\. MySQL Container



========================================================

KUBERNETES OBJECTS

========================================================



Deployment



Frontend Deployment



Backend Deployment



AI Deployment



MySQL StatefulSet



Services



Frontend Service



Backend Service



AI Service



Ingress Controller



========================================================

AWS SERVICES

========================================================



EC2

\----

Application Hosting



RDS

\----

MySQL Database



S3

\---

Image Storage



Route53

\-------

Domain



CloudFront

\----------

CDN



========================================================

BUILD ORDER

========================================================



PHASE 1

\--------

Project Setup



PHASE 2

\--------

Database Design



PHASE 3

\--------

Backend APIs



PHASE 4

\--------

Frontend UI



PHASE 5

\--------

Authentication



PHASE 6

\--------

Product Catalog



PHASE 7

\--------

Cart



PHASE 8

\--------

Orders



PHASE 9

\--------

Payments



PHASE 10

\---------

AI Detection



PHASE 11

\---------

Expert Review



PHASE 12

\---------

Admin Dashboard



PHASE 13

\---------

Docker



PHASE 14

\---------

Jenkins



PHASE 15

\---------

Kubernetes



PHASE 16

\---------

AWS Deployment



========================================================

FINAL RESULT

========================================================



Farmer Uploads Crop Image

&#x20;          +

AI Detects Disease

&#x20;          +

Expert Reviews

&#x20;          +

Suggested Pesticides/Fertilizers

&#x20;          +

Farmer Orders Online

&#x20;          +

Home Delivery

&#x20;          +

Order Tracking



END OF PROJECT NOTES

========================================================

