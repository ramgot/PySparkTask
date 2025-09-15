from pyspark.sql import SparkSession
from Task import task
# from pyspark.testing import assertDataFrameEqual
class Test:
  def test_task(self):
    spark = SparkSession.builder \
        .appName("test_products_categories") \
        .master("local[*]") \
        .getOrCreate()
  
    result = task(spark)

    expected_results = [
      ("Ноутбук Lenovo", "Компьютерная техника"),
      ("Ноутбук Lenovo", "Электроника"),
      ("Смартфон iPhone", "Мобильные устройства"),
      ("Смартфон iPhone", "Электроника"),
      ("Наушники Sony", "Аудиотехника"),
      ("Наушники Sony", "Электроника"),
      ("Мышь Logitech", "Периферия"),
      ("Мышь Logitech", "Аксессуары"),
      ("Клавиатура Razer", "Периферия"),
      ("Клавиатура Razer", "Аксессуары"),
      ("Монитор Samsung", "Компьютерная техника"),
      ("Монитор Samsung", "Электроника"),
      ("Планшет iPad", "Мобильные устройства"),
      ("Планшет iPad", "Электроника"),
      ("Фотоаппарат Canon", "Фототехника"),
      ("Фотоаппарат Canon", "Электроника"),
      ("Принтер HP", "Компьютерная техника"),
      ("Принтер HP", "Электроника"),
      ("Колонка JBL", "Unknown")
    ]
    
    assert result.count() == len(expected_results) 
    result = result.collect()
    for elem1 in expected_results:
      assert any(elem1[0] == elem2.product_name and elem1[1] == elem2.category_name for elem2 in result)

    spark.stop()