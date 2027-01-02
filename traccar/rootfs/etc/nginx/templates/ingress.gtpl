server {
    listen {{ .interface }}:{{ .port }} default_server;

    include /etc/nginx/includes/server_params.conf;
    include /etc/nginx/includes/proxy_params.conf;

    # Only the Supervisor, that runs Ingress, is let in. It takes care of the
    # login, so anyone else who reaches this port would get in without one.
    allow 172.30.32.2;
    deny all;

    location / {
        proxy_pass http://backend;

        # Traccar's web app says `<base href="/">` and uses paths that are
        # relative to that. Ingress serves the app below a path of its own,
        # so point the page to that path instead. This is all that is needed.
        sub_filter_once on;
        sub_filter '<base href="/"' '<base href="$ingress_prefix/"';

        # Keep the session cookie to the same path
        proxy_cookie_path / "$ingress_prefix/";
    }
}
