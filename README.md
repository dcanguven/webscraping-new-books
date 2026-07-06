# Book Catalog Web Scraper

A web scraping project built with Scrapy that collects information about newly published books from a popular Turkish online bookstore.

The scraper automatically extracts structured book information and exports it as JSON, making the data ready for further analysis or integration into data pipelines.


## Features

- Crawls newly published book listings
- Extracts book titles
- Extracts author information
- Extracts publisher information
- Extracts book prices
- Exports structured JSON data
- Includes a sample output file
- Respects the target website's robots.txt policy

## Tech Stack

<img width="200" height="57" alt="image" src="https://github.com/user-attachments/assets/d2f4a021-57b5-46a2-a571-725e1543fe79" />

</br>

<img width="200" height="57" alt="image" src="https://github.com/user-attachments/assets/6a235476-d362-488a-ae54-668c443a5949" />


## Project Structure

```text
.
├── newbooks/
│   ├── spiders/
│   │   └── books.py
│   ├── items.py
│   ├── middlewares.py
│   ├── pipelines.py
│   └── settings.py
├── sample_output.json
├── requirements.txt
├── scrapy.cfg
└── .gitignore
```

## Sample Output

```json
{
  "name": "Example Book",
  "author": "John Doe",
  "price": "249,90 TL",
  "publisher": "Example Publisher"
}
```

A small sample dataset is included in `sample_output.json`.

The complete scraped dataset is intentionally excluded from this repository.

## Performance

Latest execution:

| Metric | Value |
| ------- | ----- |
| Pages Crawled | 120 |
| Books Collected | 4,797 |
| Execution Time | 134 seconds |
| Average Collection Rate | 35.8 books/second |

Performance may vary depending on network conditions and website response times.

## Output Schema

| Field | Description |
| ------- | ----------- |
| name | Book title |
| author | Author name |
| price | Book price |
| publisher | Publisher name |

## Legal Notice

This project is provided for educational purposes to demonstrate web scraping techniques with Scrapy.

The repository does not include the complete scraped dataset. Users are responsible for reviewing and complying with the target website's Terms of Service and robots.txt policy before collecting data.
