import MySQLdb

try:
    db = MySQLdb.connect(host='localhost', user='root', passwd='', db='drone_db')
    cur = db.cursor()
    cur.execute('SELECT COUNT(*) FROM drones_drone')
    print('COUNT', cur.fetchone()[0])
    cur.close()
    db.close()
except Exception as e:
    print('ERROR', repr(e))
