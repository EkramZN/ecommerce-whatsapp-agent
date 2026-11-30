\# E-Commerce WhatsApp AI Agent



An autonomous WhatsApp agent for an e-commerce store. It understands Arabic and English, manages shopping carts, places orders, tracks shipments, and cancels orders. It uses Gemini 2.5 with multi-tool calling, backed by a FastAPI + SQLite store.



\## Architecture

1\. \*\*Ingress\*\*: WhatsApp via the `neonize` library (one session per phone number)

2\. \*\*Reasoner\*\*: Gemini 2.5 agent (intent analysis, chat memory, automatic tool calling)

3\. \*\*Tools\*\*: 10 Python functions with type hints and docstrings that call the backend over HTTP

4\. \*\*Backend\*\*: FastAPI + SQLite store (real stock deduction and restoration)



\## Features

\- Multi-tool calling in a single message (search, add to cart, checkout in one turn)

\- Zero-hallucination policy: prices and stock only come from backend calls

\- Per-phone-number session isolation

\- Replies in the customer's language (Arabic/English), prices in \*\*bold\*\*



\## Project Structure

```

ecommerce-whatsapp-agent/

├── backend/            # FastAPI store (main.py, models.py, database.py, schemas.py, seed\_data.py)

├── tools.py            # 10 agent tools

├── agent.py            # Gemini agent + chat sessions

├── bot.py              # WhatsApp bot (neonize, QR login)

├── chat\_simulate.py    # Terminal chat simulator (no phone needed)

├── requirements.txt

├── .env.example

└── README.md

```



\## Installation

```bash

git clone https://github.com/YOUR\_USERNAME/ecommerce-whatsapp-agent.git

cd ecommerce-whatsapp-agent

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

```



\## Configuration

```bash

copy .env.example .env

```

Open `.env` and set your `GEMINI\_API\_KEY`.



\## Running



\*\*1. Start the backend\*\* (seed the database first time only)

```bash

cd backend

python seed\_data.py

uvicorn main:app --reload

```

API docs: http://127.0.0.1:8000/docs



\*\*2a. Terminal simulator (no phone needed)\*\*

```bash

python chat\_simulate.py

```



\*\*2b. Live WhatsApp bot\*\*

```bash

python bot.py

```

Scan the QR code from WhatsApp > Settings > Linked Devices > Link a Device.



\## Tools

| # | Tool | Endpoint |

|---|---|---|

| 1 | list\_categories | GET /categories/ |

| 2 | search\_products | GET /products/ |

| 3 | get\_product\_details | GET /products/{id}/ |

| 4 | get\_customer\_cart | GET /cart/{name}/ |

| 5 | add\_item\_to\_cart | POST /cart/items/ |

| 6 | remove\_cart\_item | DELETE /cart/items/{id}/ |

| 7 | clear\_customer\_cart | DELETE /cart/{name}/ |

| 8 | checkout\_cart | POST /orders/checkout/ |

| 9 | track\_order | GET /orders/{id}/ |

| 10 | cancel\_order | PUT /orders/{id}/cancel/ |



\## Example Multi-Tool Message

> "مساء الخير، شوفلي الكيبورد الميكانيكال والماوس الجيمينج متاحين ولا لأ؟ وضيفلي واحد من كل نوع للسلة، واعملي تشيك أوت لعنواني في القاهرة - المعادي."



The agent searches both products, adds both to the cart, and checks out in one turn.



\## Author

Ekram Adham Zidane

