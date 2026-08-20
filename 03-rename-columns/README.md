# Rename Columns

<div align="center">
  <img src="./rename_columns.png" alt="Rename Columns Function" width="700">
</div>

### Fonksiyonun Temel Amacı

Bu fonksiyonun amacı Pandas DataFrame içerisinde bulunan kolon isimlerini alınan parametre tarafından verilen bir eşleştirmeye göre yeniden adlandırmaktır.

Fonksiyon:

- Pandas DataFrame kontrolü yapar.
- `mapping` parametresinin dictionary olup olmadığını kontrol eder.
- Yeniden adlandırılmak istenen kolonların DataFrame içerisinde bulunup bulunmadığını kontrol eder.
- Yeni kolon isimlerinin string ve boş olmayan değerler olmasını sağlar.
- Yeniden adlandırma sonucunda duplicate kolon isimleri oluşup oluşmayacağını kontrol eder.
- Tüm kontroller başarılı olduğunda kolon isimlerini yeniden adlandırır.
- Yapılan değişiklikleri `mapping` sözlüğü ile birlikte döndürür.

Örneğin fonskiyon girdisi bu şekilde olduğunda,

    mapping = {
        "name": "customer_name",
        "email": "customer_email"
    }

`name   → customer_name`  ve `email  → customer_email` olarak güncellenmiş olur. 

### Fonksiyonun Oluşturulması


    def rename_columns(
        df: pd.DataFrame,
        mapping: dict[str, str]
    ) -> tuple[pd.DataFrame, dict[str, str]]:

Fonksiyon iki adet parametre almaktadır. İlk parametre `df`, üzerinde işlem yapılacak Pandas DataFrame'dir.
İkinci parametre `mapping`, eski kolon isimleri ile yeni kolon isimlerini eşleştiren dictionary yapısıdır.

    mapping = {
        "name": "customer_name",
        "age": "customer_age"
    }

Burada dictionary içerisindeki key (name,age) değerleri mevcut kolon isimlerini, value(customer_name,customer_age) değerleri ise kullanılacak yeni kolon adlarını temsil eder.
Fonksiyon çıktı olarak bir tuple döndürür.

1. Kolon isimleri değiştirilmiş DataFrame
2. Kullanılan mapping dictionary

bulunur.

### DataFrame Tip Kontrolü

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "The parameter must be a pandas DataFrame."
        )

Fonksiyonun doğru veri tipi ile çalıştığından emin olmak için `isinstance()` kullanıyoruz.
`isinstance(df, pd.DataFrame)` ifadesi `df` değişkeninin Pandas DataFrame olup olmadığını kontrol eder.

Eğer gönderilen değer DataFrame değilse `TypeError` oluşturulur ve fonksiyon çalışmayı durdurur.
Bu kontrol sayesinde fonksiyonun beklenmeyen bir veri tipi üzerinde çalışması engellenir.

### mapping Parametresinin Kontrol Edilmesi


    if not isinstance(mapping, dict):
        raise TypeError(
            "The mapping parameter must be a dict[str, str]."
        )

`mapping` parametresinin dictionary olması beklenmektedir.

Örneğin:

    {
        "name": "customer_name",
        "email": "customer_email"
    }

geçerli bir mapping sözlüğüdür.

Dictionary kullanılmasının temel nedeni, eski kolon adı ile yeni kolon adını key-value yapısı içerisinde açık bir şekilde eşleştirebilmektir.
Eğer `mapping` bir dictionary değilse `TypeError` oluşturulur.

### Mevcut Kolonların Kontrol Edilmesi

    missing_columns = []
    
    for old_name in mapping.keys():
    
        if old_name not in df.columns:
            missing_columns.append(old_name)

Fonksiyon parametre olarak alınan kolon adlarının DataFrame içerisinde gerçekten bulunup bulunmadığını kontrol eder.
Eğer hatalı verilen bir kolon adı var ise bu kolonadı `missing_columns` listesine alınır.

    if missing_columns:
        raise ValueError(
            f"The following column(s) are missing: "
            f"{', '.join(missing_columns)}"
        )

İle hata çıktısı üretilerek bilgi verilir.
Burada yalnızca işlemin başarısız olduğu belirtilmez, bulunamayan kolon isimleri de kullanıcıya gösterilir.
Bu yaklaşım özellikle birden fazla kolon ile çalışırken hangi kolonların eksik olduğunu kolayca tespit etmemizi sağlar.

### Yeni Kolon İsimlerinin Kontrol Edilmesi

    for new_name in mapping.values():
    
        if not isinstance(new_name, str):
            raise TypeError(
                "New column names must be strings."
            )
    
        if new_name.strip() == "":
            raise ValueError(
                "The new column name cannot be empty."
            )

Fonskiyo parametresi olarak alınan yeni kolon isimlerinin string olması gerekir.
Kullanıcı bir int(sayı) ve ya boş strig göndermesi halinde hata mesajı oluşmaktadır. 

    {
        "name": "   "
    }

gibi yalnızca boşluklardan oluşan kolon isimleri de geçersiz kabul edilir. Bu nedenle `strip()` kullanılarak yeni kolon adının gerçekten bir değer içerip içermediği kontrol edilir.

### Duplicate Kolon Kontrolü

Fonksiyonun önemli kontrollerinden biri de yeniden adlandırma sonucunda duplicate kolon isimlerinin oluşmasını engellemektir. Çoklu kolon olan verilerde aynı kolon adı tekrarı sıkça olabilecek bir durumdur. 
Bu durumun önüne geçmek adına bu kontrolün eklenmesi gerekmektedir. 

    future_columns = list(df.columns)

Burada mevcut kolon isimlerinin bir kopyasını oluşturuyoruz ve future_columns değişkenine aktarıyoruz. 
Daha sonra mapping içerisindeki değişiklikleri gerçek DataFrame üzerinde uygulamadan önce bu geçici liste üzerinde simüle ediyoruz:

    for old_name, new_name in mapping.items():
    
        index = future_columns.index(old_name)
        future_columns[index] = new_name

`for` döngüsü ile mapping içerisindeki key değerlerini `old_name`, value değerlerini ise `new_name` değişkenine aktarıyoruz. 
sonuç olarak elimide iki değişken olmuş oluyor. Burada `.items()` kullanmamızın nedeni dictionary içerisindeki key ve value değerlerine aynı anda ulaşmak istememizdir.

`.items()` daha net anlamak için şunu açıklamak gerekir elimizde aşağıdaki gibi bir dict olsun. 
   
     mapping = {
        "name": "full_name",
        "age": "customer_age",
        "city": "location"
    }

mapping.key() bize name, age ve city değerlerini verir.
mapping.value() bize full_name, customer_age ve location değerlerini verir.
mapping.items() ise key ve value değerlerini çiftler halinde birlikte verir. Bu örnekte (“name”, “full_name”), (“age”, “customer_age”) ve (“city”, “location”) şeklinde üç adet key-value çifti elde ederiz.

`index` değişkeni ise bize eski kolondaki değiştirilecek kolon adını bulmamıza yardımcı olmaktadır. Örneğin `["name", "age", "city"]` listesinde age kolonunun index değeri 1'dir. Bu index değerini saklayarak yeni kolon adını doğru konumdaki eski kolonun yerine yerleştirebiliriz. 
`future_columns[index] = new_name` eski ismin yerini bulup yeni isim ile güncellemiş oluyoruz. 

kısaca yukarıdaki üç satırlık for döngüsünün temel amacı mapping içerisinde belirtilen eski kolonların listedeki konumlarını buluyor, bu konumlardaki kolon isimlerini yeni isimleriyle değiştiriyor ve böylece gerçek DataFrame üzerinde değişiklik yapmadan önce yeniden adlandırma sonucunda oluşacak kolon yapısını kontrol edilebilir hale getiriyoruz.

Örneğin DataFrame içerisinde name,email, age gibi kolonların olduğunu düşünelim.
Şöyle bir mapping verilirse:

    {
        "name": "email"
    }

yeniden adlandırma sonucunda iki adet email olacaktır. Bu durum da duplicate kolon isimleri oluşacaktır.
Bunu gerçek DataFrame'e uygulamadan önce kontrol etmek için:

    if len(future_columns) != len(set(future_columns)):
        raise ValueError(
            "Duplicate column names are created as a result of renaming."
        )

`set()` tekrar eden değerleri tekilleştirdiği için iki uzunluk birbirinden farklıysa duplicate kolon isimleri oluşmuş demektir.
Bu kontrol, DataFrame'in belirsiz veya problemli bir yapıya dönüşmesini önlemek açısından önemlidir.

### Kolonların Yeniden Adlandırılması

`df = df.rename(columns=mapping)`

Tüm kontroller başarılı olduktan sonra `rename()` metodu kullanılarak kolon isimleri değiştirilir.
Burada `mapping` içerisindeki key değerleri mevcut kolon isimlerini, value değerleri ise yeni kolon isimlerini temsil eder.

### Fonksiyonun Çıktısı

    return df, mapping

Fonksiyon iki değer döndürür. İlk değer `df` kolon isimleri yeniden adlandırılmış DataFrame'dir.
İkinci değer `mapping` yapılan kolon adı değişikliklerini gösteren dictionary'dir.
fonskiyon çıktısı "yeniden adlandırılmış DataFrame + Kolon isimleri değişikliklerini gösteren mapping" olur. 

## Kullanım Örneği

Bu fonksiyonu kullanmak için öncelikle Pandas ile bir DataFrame oluşturabilir ve daha sonra `rename_columns()` fonksiyonuna bir mapping gönderebiliriz.

    import pandas as pd
    
    from rename_columns import rename_columns
    
    df = pd.DataFrame({
        "name": ["Ali", "Ayşe", "Mehmet"],
        "age": [25, 30, 35],
        "city": ["Ankara", "İzmir", "Bursa"]
    })
    
    mapping = {
        "name": "customer_name",
        "age": "customer_age",
        "city": "customer_city"
    }
    
    renamed_df, column_mapping = rename_columns(
        df,
        mapping
    )
    
    print(renamed_df)
    
    # Yapılan kolon adı değişikliklerini gösterir.
    print(column_mapping)


Bu örnekte "name → customer_name" , "age  → customer_age" , "city → customer_city"
şeklinde kolon isimleri değiştirilir.

`renamed_df` yeniden adlandırılmış DataFrame'i, `column_mapping` ise yapılan değişikliklerin mapping karşılığını içerir.