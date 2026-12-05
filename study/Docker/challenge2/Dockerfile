FROM fedora

RUN dnf -y install httpd

ADD webserver.tar.gz /var/www/html

ENTRYPOINT [ "/usr/sbin/httpd" ]

CMD ["-D","FOREGROUND"]