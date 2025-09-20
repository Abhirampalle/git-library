from flask import Flask, render_template, request, redirect, url_for, flash
from inventory_utils import add_book, search_book, delete_book, generate_report
from bulk_utils import bulk_upload, bulk_download
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for flash messages

@app.route('/')
def index():
    report = generate_report()
    return render_template('index.html', report=report)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        book = [
            request.form['title'],
            request.form['author'],
            request.form['isbn'],
            request.form['price'],
            request.form['status']
        ]
        add_book(book)
        flash('Book added successfully!')
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/search', methods=['GET', 'POST'])
def search():
    results = []
    if request.method == 'POST':
        keyword = request.form['keyword']
        results = search_book(keyword)
    return render_template('search.html', results=results)

@app.route('/delete', methods=['POST'])
def delete():
    isbn = request.form['isbn']
    delete_book(isbn)
    flash('Book deleted if ISBN matched.')
    return redirect(url_for('index'))

@app.route('/bulk_upload', methods=['GET', 'POST'])
def bulk_upload_route():
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename.endswith('.csv'):
            filepath = os.path.join('uploads', file.filename)
            os.makedirs('uploads', exist_ok=True)
            file.save(filepath)
            bulk_upload(filepath)
            flash('Bulk upload completed.')
        else:
            flash('Please upload a valid CSV file.')
        return redirect(url_for('index'))
    return render_template('bulk_upload.html')

@app.route('/bulk_download')
def bulk_download_route():
    export_file = 'exported_books.csv'
    bulk_download(export_file=export_file)
    return redirect(f'/{export_file}')

if __name__ == '__main__':
    app.run(debug=True)