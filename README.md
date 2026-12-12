# İki Kaplumbağa Launch Dosyası (`launch_py`)

Bu proje, **Ubuntu 22.04** ve **ROS 2 Humble** üzerinde geliştirilen `launch_py` paketi kapsamında hazırlanmış **İki Kaplumbağa Launch Dosyası** ödevini içerir. Amaç, tek bir launch dosyası (`iki_kaplumbaga.launch.py`) aracılığıyla iki ayrı `turtlesim_node` simülatörünü ve her biri için `daire_param` hareket düğümünü `kt1` ve `kt2` isim alanları (`namespace`) altında birbirine karışmadan başlatmak, hız parametrelerini komut satırı argümanlarıyla (`hiz1`, `hiz2`) veya bonus olarak YAML dosyasından (`use_yaml:=true`) yönetmektir.

---

## Ödevin Kapsamı ve Mimari Yaklaşım

- **İki Ayrı Simülatör (`kt1` ve `kt2`):** `turtlesim` paketindeki `turtlesim_node` düğümü `/kt1` ve `/kt2` isim alanları altında ayrı pencereler ve ayrı topic ağaçlarıyla başlatılır.
- **Bağıl Topic ve İzolasyon:** `daire_param` düğümü, kendi isim alanının altındaki bağıl `turtle1/cmd_vel` topic'ine `geometry_msgs/msg/Twist` mesajları yayınlar. Böylece `/kt1` düğümleri yalnızca `/kt1/turtle1/cmd_vel` üzerinden `/kt1/sim` düğümüne, `/kt2` düğümleri de yalnızca `/kt2/turtle1/cmd_vel` üzerinden `/kt2/sim` düğümüne bağlanır; isim alanları arasında çapraz bağlantı oluşmaz.
- **Komut Satırı Argümanları (`hiz1`, `hiz2`):** Launch dosyasında tanımlanan `hiz1` ve `hiz2` argümanları sayesinde iki kaplumbağanın doğrusal hızları (`linear_x`) terminalden bağımsız olarak verilebilir.
- **Bonus — YAML Parametre Okuma (`use_yaml:=true`):** `config/iki_kaplumbaga.yaml` dosyasında tanımlanan parametreler `use_yaml:=true` argümanı verildiğinde düğümlere aktarılır.

---

## Simülasyon Görüntüsü

Komut satırı argümanları (`hiz1`, `hiz2`) ile çalıştırma:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.2 hiz2:=2.2
```

Bu görüntüde iki ayrı `turtlesim_node` penceresi ve `daire_param` hareket düğümlerinin terminal çıktıları görülmektedir. `/kt1` ve `/kt2` isim alanlarındaki kaplumbağalar kendi simülatörlerinde dairesel hareket gerçekleştirmektedir.

![İki Kaplumbağa Simülasyonu](calisma.png)

---

## Düğüm ve Topic Grafiği (`rqt_graph`)

Launch dosyası çalışırken düğüm ve topic bağlantılarını incelemek için `rqt_graph` aracı kullanılır.

```bash
rqt_graph
```

Aşağıdaki grafikte `/kt1` ve `/kt2` isim alanlarının birbirinden bağımsız olduğu görülmektedir. `/kt1/daire_param_1` düğümü yalnızca `/kt1/turtle1/cmd_vel` üzerinden `/kt1/sim` düğümüne, `/kt2/daire_param_2` düğümü ise yalnızca `/kt2/turtle1/cmd_vel` üzerinden `/kt2/sim` düğümüne bağlanmaktadır. Böylece iki isim alanı arasında çapraz bağlantı oluşmamaktadır.

![Düğüm ve Topic Bağlantı Grafiği](rqt_graph1.png)

---

## Kurulum, Derleme ve Kaynaklama

ROS 2 Humble ortamını ve çalışma alanını (`~/ros2_ws`) hazırladıktan sonra paketi derleyip `install/setup.bash` dosyasını kaynaklamak gerekir:

```bash
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

---

## Çalıştırma Komutları

### 1. Komut Satırı Argümanlarıyla (`hiz1` ve `hiz2`) Çalıştırma

İki kaplumbağayı komut satırından verilen hız argümanlarıyla başlatmak için:

```bash
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.2 hiz2:=2.2
```

### 2. Bonus — Parametreleri YAML Dosyasından Okuyarak Çalıştırma

`config/iki_kaplumbaga.yaml` dosyasında tanımlanan hız ve açısal hız parametrelerini kullanarak başlatmak için:

```bash
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py use_yaml:=true
```

### 3. `rqt_graph` ile Düğüm ve Topic Bağlantılarını İnceleme

Launch dosyası çalışırken yeni bir terminal açıp düğümler ve topic'ler arasındaki bağlantıyı görselleştirmek için:

```bash
source ~/ros2_ws/install/setup.bash
rqt_graph
```
