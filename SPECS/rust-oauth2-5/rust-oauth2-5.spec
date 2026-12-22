# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name oauth2
%global full_version 5.0.0
%global pkgname oauth2-5

Name:           rust-oauth2-5
Version:        5.0.0
Release:        %autorelease
Summary:        Rust crate "oauth2"
License:        MIT OR Apache-2.0
URL:            https://github.com/ramosbugs/oauth2-rs
#!RemoteAsset:  sha256:51e219e79014df21a225b1860a479e2dcd7cbd9130f4defd4bd0e191ea31d67d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(base64-0.21/default) >= 0.21.0
Requires:       crate(chrono-0.4/clock) >= 0.4.31
Requires:       crate(chrono-0.4/serde) >= 0.4.31
Requires:       crate(chrono-0.4/std) >= 0.4.31
Requires:       crate(chrono-0.4/wasmbind) >= 0.4.31
Requires:       crate(getrandom-0.2/default) >= 0.2.0
Requires:       crate(getrandom-0.2/js) >= 0.2.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(rand-0.8/default) >= 0.8.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(serde-path-to-error-0.1/default) >= 0.1.2
Requires:       crate(sha2-0.10/default) >= 0.10.0
Requires:       crate(thiserror-1/default) >= 1.0.0
Requires:       crate(url-2/default) >= 2.1.0
Requires:       crate(url-2/serde) >= 2.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/pkce-plain) = %{version}
Provides:       crate(%{pkgname}/timing-resistant-secret-traits) = %{version}

%description
Source code for takopackized Rust crate "oauth2"

%package     -n %{name}+curl
Summary:        Extensible, strongly-typed implementation of OAuth2 - feature "curl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(curl-0.4/default) >= 0.4.0
Provides:       crate(%{pkgname}/curl) = %{version}

%description -n %{name}+curl
This metapackage enables feature "curl" for the Rust oauth2 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Extensible, strongly-typed implementation of OAuth2 - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(%{pkgname}/rustls-tls) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust oauth2 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+native-tls
Summary:        Extensible, strongly-typed implementation of OAuth2 - feature "native-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12/native-tls) >= 0.12.0
Provides:       crate(%{pkgname}/native-tls) = %{version}

%description -n %{name}+native-tls
This metapackage enables feature "native-tls" for the Rust oauth2 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest
Summary:        Extensible, strongly-typed implementation of OAuth2 - feature "reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12) >= 0.12.0
Provides:       crate(%{pkgname}/reqwest) = %{version}

%description -n %{name}+reqwest
This metapackage enables feature "reqwest" for the Rust oauth2 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-blocking
Summary:        Extensible, strongly-typed implementation of OAuth2 - feature "reqwest-blocking"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12/blocking) >= 0.12.0
Provides:       crate(%{pkgname}/reqwest-blocking) = %{version}

%description -n %{name}+reqwest-blocking
This metapackage enables feature "reqwest-blocking" for the Rust oauth2 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustls-tls
Summary:        Extensible, strongly-typed implementation of OAuth2 - feature "rustls-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12/rustls-tls) >= 0.12.0
Provides:       crate(%{pkgname}/rustls-tls) = %{version}

%description -n %{name}+rustls-tls
This metapackage enables feature "rustls-tls" for the Rust oauth2 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ureq
Summary:        Extensible, strongly-typed implementation of OAuth2 - feature "ureq"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ureq-2/default) >= 2.0.0
Provides:       crate(%{pkgname}/ureq) = %{version}

%description -n %{name}+ureq
This metapackage enables feature "ureq" for the Rust oauth2 crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
