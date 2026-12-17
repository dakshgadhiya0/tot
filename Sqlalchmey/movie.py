from flask import Flask,request,jsonify
from flask_sqlalchemy import SQLAlchemy

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///movies.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db=SQLAlchemy(app)

class Movie(db.Model):
    __tablename__='movie'

    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    genre=db.Column(db.String(50),nullable=False)
    rating=db.Column(db.Float,nullable=False)

    def format(self):
        return{
            'id':self.id,
            'name':self.name,
            'genre':self.genre,
            'rating':self.rating
        }

with app.app_context():
    db.create_all()

with app.app_context():
    if not Movie.query.first():
        movies=[
            Movie(name='Inception',genre='Sci-Fi',rating=8.8),
            Movie(name='The Dark Knight',genre='Action',rating=9.0),
            Movie(name='Interstellar',genre='Sci-Fi',rating=8.7),
            Movie(name='Parasite',genre='Thriller',rating=8.5),
            Movie(name='Avengers: Endgame',genre='Action',rating=8.4),
            Movie(name='The Matrix',genre='Sci-Fi',rating=8.7),
            Movie(name='Joker',genre='Drama',rating=8.4),
        ]
        db.session.bulk_save_objects(movies)
        db.session.commit()

@app.route('/movies/filter')
def filter_movies():
    genre=request.args.get('genre')

    movies=Movie.query.filter(Movie.genre.ilike(genre)).all()

    results=[movie.format() for movie in movies]

    return jsonify({
        'success':True,
        'count':len(results),
        'results':results
    })

@app.route('/movies/sort')
def sort_movies():

    movies=Movie.query.order_by(Movie.rating.desc()).all()
    results=[movie.format() for movie in movies]

    return jsonify({
        'success':True,
        'count':len(results),
        'results':results
    })

@app.route('/movies')
def get_movies():
    page=request.args.get('page',1,type=int)
    per_page=2

    pagination= Movie.query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    movies=[movie.format() for movie in pagination.items]

    return jsonify({
        'success':True,
        'page':page,
        'per_page':per_page,
        'total_records':pagination.total,
        'total_pages':pagination.pages,
        'has_next':pagination.has_next,
        'has_prev':pagination.has_prev,
        'results':movies
    })  

if __name__=='__main__':
    app.run(debug=True)