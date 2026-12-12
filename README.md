İki Kaplumbağa Launch Dosyası (launch_py)

Bu proje, Ubuntu 22.04 ve ROS 2 Humble ortamında gerçekleştirilen iki kaplumbağayı aynı anda çalıştırma ödevini kapsamaktadır.

Projenin amacı, tek bir launch dosyası kullanarak iki ayrı TurtleSim simülatörünü başlatmak ve her kaplumbağanın birbirinden bağımsız hareket etmesini sağlamaktır. Bunun için kt1 ve kt2 isim alanları (namespace) kullanılmıştır.

Projenin Özellikleri

İki ayrı TurtleSim simülatörü aynı anda çalıştırılır.

Her simülatör farklı bir namespace altında başlatılır.

Her kaplumbağa için ayrı daire_param düğümü oluşturulur.

Kaplumbağaların doğrusal hızları hiz1 ve hiz2 parametreleriyle ayarlanabilir.

Bonus olarak hız ve hareket parametreleri YAML dosyasından okunabilir.

Namespace kullanımı sayesinde iki kaplumbağanın topic bağlantıları birbirinden bağımsızdır.

![İki Kaplumbağa Simülasyonu](calisma.png)
Simülasyon Çıktısı

İki kaplumbağa aşağıdaki komut kullanılarak farklı hız değerleriyle başlatılmıştır:

ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=2.0 hiz2:=3.0

Çalıştırma sonucunda iki ayrı TurtleSim penceresi açılır. Her iki kaplumbağa kendi simülatöründe dairesel hareket gerçekleştirir.



Düğüm ve Topic Grafiği

Projedeki düğüm ve topic bağlantılarını incelemek için rqt_graph aracı kullanılmıştır.

![Düğüm ve Topic Grafiği](rqt_graph1.png)
rqt_graph

Oluşturulan grafikte /kt1 ve /kt2 isim alanları altında çalışan düğümler ve topic bağlantıları görülmektedir. Her kaplumbağa kendi simülatörüne ait cmd_vel topic'i üzerinden hareket komutlarını alır. Böylece iki simülatör arasında bağlantı karışıklığı oluşmaz.



Kurulum ve Derleme

Öncelikle ROS 2 Humble ortamı kaynaklanır ve çalışma alanına geçilir.

source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash

Çalıştırma

1. Hız parametreleriyle çalıştırma:

ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=2.0 hiz2:=3.0

2. YAML dosyasıyla çalıştırma (Bonus):

ros2 launch launch_py iki_kaplumbaga.launch.py use_yaml:=true

3. Düğüm ve topic grafiğini görüntüleme:

rqt_graph
