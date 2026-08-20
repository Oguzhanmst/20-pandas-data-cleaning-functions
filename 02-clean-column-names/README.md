# Clean Column Names

<div align="center">
  <img src="./clean_column_names.png" alt="Clean Column Names Function" width="700">
</div>

### Fonksiyonun Temel Amacı

Bu fonksiyonun amacı, DataFrame içerisinde bulunan kolon isimlerini standart ve kullanılabilir bir formata dönüştürmektir.

Fonksiyon kolon isimlerinin:

- Başındaki ve sonundaki boşlukları temizler.
- Tüm harfleri küçük harfe dönüştürür.
- Bir veya daha fazla boşluk karakterini `_` (alttan tire) ile değiştirir.
- Temizleme sonucunda aynı kolon isimlerinin oluşup oluşmadığını kontrol eder.
- Yapılan eski ve yeni kolon isimlerinin eşleşmesini bir sözlük olarak döndürür.

`" Customer Name "` → `"customer_name"`

Bu işlem özellikle farklı kaynaklardan gelen ve kolon isimleri düzensiz olan DataFrame'leri standartlaştırmak için kullanılabilir.

### Fonksiyonun Oluşturulması

    def clean_column_names(
        df: pd.DataFrame
    ) -> tuple[pd.DataFrame, dict[str, str]]:

Bu fonksiyon `df` adında bir Pandas DataFrame alır. Fonksiyon çıktı olarak bir tuple döndürür. Bu tuple içerisinde iki değer bulunur:
Temizlenmiş DataFrame ve Eski ve yeni kolon isimlerini eşleştiren bir sözlük

Örneğin fonksiyon sonucunda:

    {
        " First Name ": "first_name",
        "Last Name": "last_name"
    }

şeklinde bir mapping elde edilebilir. Mapping : verileri anahtar-değer (key-value) çiftleri halinde eşleştirerek saklayan bir veri yapısı türüdür.

### DataFrame Tip Kontrolü

    if not isinstance(df, pd.DataFrame):
        raise TypeError("The parameter must be a pandas DataFrame.")

Fonksiyonun doğru veri tipi ile çalıştığından emin olmak için `isinstance()` kullanıyoruz.
`isinstance(df, pd.DataFrame)` ifadesi bize `df` değişkeninin bir Pandas DataFrame olup olmadığını kontrol eder buna göre bir yanıt verir.
Eğer sonuç doğru ise fonksiyon çalışmaya devam eder. Eğer yanlış ise TypeError oluşturarak kullanıcıya gönderilen parametrenin Pandas DataFrame olması gerektiğini söyleriz.

### Boş DataFrame Kontrolü

    if df.empty:
        return df, {}

df.empty, DataFrame'in boş olup olmadığını kontrol eder. Eğer DataFrame boşsa kolon isimleri üzerinde herhangi bir işlem yapmamıza gerek yoktur. Bu durumda mevcut DataFrame'i ve boş bir sözlüğü döndürürüz

    return df, {}

### Eski Kolon İsimlerinin Saklanması

    old_columns = list(df.columns)

df.columns DataFrame içerisindeki kolon isimlerine erişmemizi sağlar. Burada list() kullanarak mevcut kolon isimlerini liste haline getiriyoruz ve bir değişkende saklıyoruz. 
Bunu yapmamızın nedeni, temizleme işleminden sonra eski ve yeni kolon isimlerini karşılaştırarak çıktı üretmek içindir.

### Kolon İsimlerinin Temizlenmesi

    new_columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )

Bu bölümde kolon isimlerini adım adım standartlaştırıyoruz.

    .str.strip()

Kolon isimlerinin başında ve sonunda bulunan boşlukları temizler.

    .str.lower()

Kolon isminde bulunan büyük harfleri küçük harfe dönüştürür.

    .str.replace(r"\s+", "_", regex=True)

Bir veya daha fazla boşluk karakterini `_` ile değiştirir.
Burada `r"\s+"` bir veya daha fazla whitespace karakterini ifade eder.
Regex kendine ait bir kullanım dili mevcuttur bunu tarayıcı üzerinden detaylıca kontrol edebilirsiniz. 


Sonuç olarak `" Customer Name "` şu hale gelir `"customer_name"`

### Duplicate Kolon Kontrolü

    if len(set(new_columns)) != len(new_columns):
        raise ValueError(
            "Duplicate column names emerged after the column names were cleaned."
        )

Kolon isimlerini temizledikten sonra yeni kolon isimleri arasında tekrar eden isimlerin oluşup oluşmadığını kontrol ediyoruz.
Bu durum çok sık olmamakla beraber tekrar eden isimler veya duplicate kolon olma ihtimalinide göze alarak kontrol etmetke fayda vardır. 

Örneğin başlangıçta `["Name", " Name "]` şeklinde iki farklı kolonumuz olduğunu düşünelim. Temizleme işleminden sonra ikisi de `["name", "name"]`
haline gelecektir. Bu durumda aynı isimde iki kolon oluşmuş olur. `set()` tekrar eden değerleri tekilleştirir. Bu nedenle:

`len(set(new_columns))` ile `len(new_columns)` değerlerini karşılaştırıyoruz.
Eğer bu iki değer birbirinden farklıysa duplicate kolon isimleri oluşmuş demektir ve `ValueError` ile işlemi durduruyoruz.
Bu kontrol, temizleme işlemi sonucunda DataFrame'in geçersiz veya belirsiz bir yapıya dönüşmesini önlemek için önemlidir.

### DataFrame Kolonlarının Güncellenmesi

    df.columns = new_columns

Burada temizlik yapmak istediğimiz yeni kolon isimlerini DataFrame'e uyguluyoruz. 
Artık DataFrame kolon isimleri temizlenmiş ve standartlaştırılmış halindedir.

### Eski ve Yeni İsimlerin Eşleştirilmesi

    names = dict(zip(old_columns, new_columns))

Burada `zip()` kullanarak eski kolon isimleri ile yeni kolon isimlerini eşleştiriyoruz.
zipin temel amacı iki veya daha fazla listeyi ya da veriyi sıra ile birbirine bağlar
Daha sonra `dict()` kullanarak bu eşleşmeleri bir dictionary haline getiriyoruz.

Örneğin:

    old_columns = [" Customer Name ", "Age"]

    new_columns = ["customer_name", "age"]

sonucunda:

    {
        " Customer Name ": "customer_name",
        "Age": "age"
    }

şeklinde bir sözlük elde ederiz. Bu sözlük sayesinde fonksiyonun kolon isimlerinde hangi değişiklikleri yaptığını görebiliriz.

### Fonksiyonun Çıktısı

    return df, names

Fonksiyonumuz iki değer döndürür. İlk değişken olan `df` Kolon isimleri temizlenmiş DataFrame'dir.
İkinci değişken olan `names` Eski kolon isimleri ile yeni kolon isimlerini gösteren dictionary.

Dolayısıyla fonksiyonumuzun çıktısı:
Temizlenmiş DataFrame + Kolon isimleri değişikliklerini gösteren dictionary şeklindedir.

## Kullanım Örneği

Bu fonksiyonu kullanmak için öncelikle Pandas ile bir DataFrame oluşturabilir ve daha sonra `clean_column_names()` fonksiyonuna gönderebiliriz.

    import pandas as pd

    from clean_column_names import clean_column_names

    df = pd.DataFrame({
        " Customer Name ": ["Ali", "Ayşe", "Mehmet"],
        "Customer Age": [25, 30, 35],
        " City ": ["Ankara", "İzmir", "Bursa"]
    })

    cleaned_df, column_mapping = clean_column_names(df)

    print(cleaned_df)

    # Eski ve yeni kolon isimlerini gösterir.
    print(column_mapping)

Bu örnekte kolon isimleri fonksiyon tarafından temizlenerek:

    customer_name
    customer_age
    city

haline getirilir.