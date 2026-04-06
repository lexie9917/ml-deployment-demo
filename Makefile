.PHONY: get-data scrape clean classify explore scale train all
get-data: ; . .venv/bin/activate && python src/fetch_data.py --all
scrape:   ; . .venv/bin/activate && python src/scrape.py
clean:    ; . .venv/bin/activate && python src/clean_books.py --remove-punct --to-sqlite
classify: ; . .venv/bin/activate && python src/classify.py --model logreg
explore:  ; . .venv/bin/activate && python src/explore.py
scale:    ; . .venv/bin/activate && python src/scale_store.py
train:    ; . .venv/bin/activate && python src/train.py
all: get-data scrape clean classify
