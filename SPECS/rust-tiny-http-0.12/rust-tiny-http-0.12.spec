# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name tiny_http
%global full_version 0.12.0
%global pkgname tiny-http-0.12

Name:           rust-tiny-http-0.12
Version:        0.12.0
Release:        %autorelease
Summary:        Rust crate "tiny_http"
License:        MIT OR Apache-2.0
URL:            https://github.com/tiny-http/tiny-http
#!RemoteAsset:  sha256:389915df6413a2e74fb181895f933386023c71110878cd0825588928e64cdc82
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ascii-1/default) >= 1.0.0
Requires:       crate(chunked-transfer-1/default) >= 1.0.0
Requires:       crate(httpdate-1/default) >= 1.0.2
Requires:       crate(log-0.4/default) >= 0.4.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "tiny_http"

%package     -n %{name}+openssl
Summary:        Low level HTTP server library - feature "openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(openssl-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/openssl) = %{version}

%description -n %{name}+openssl
This metapackage enables feature "openssl" for the Rust tiny_http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustls
Summary:        Low level HTTP server library - feature "rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rustls-0.20/default) >= 0.20.0
Provides:       crate(%{pkgname}/rustls) = %{version}

%description -n %{name}+rustls
This metapackage enables feature "rustls" for the Rust tiny_http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustls-pemfile
Summary:        Low level HTTP server library - feature "rustls-pemfile"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rustls-pemfile-0.2/default) >= 0.2.1
Provides:       crate(%{pkgname}/rustls-pemfile) = %{version}

%description -n %{name}+rustls-pemfile
This metapackage enables feature "rustls-pemfile" for the Rust tiny_http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ssl-openssl
Summary:        Low level HTTP server library - feature "ssl-openssl" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/openssl) = %{version}
Requires:       crate(%{pkgname}/zeroize) = %{version}
Provides:       crate(%{pkgname}/ssl) = %{version}
Provides:       crate(%{pkgname}/ssl-openssl) = %{version}

%description -n %{name}+ssl-openssl
This metapackage enables feature "ssl-openssl" for the Rust tiny_http crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "ssl" feature.

%package     -n %{name}+ssl-rustls
Summary:        Low level HTTP server library - feature "ssl-rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rustls) = %{version}
Requires:       crate(%{pkgname}/rustls-pemfile) = %{version}
Requires:       crate(%{pkgname}/zeroize) = %{version}
Provides:       crate(%{pkgname}/ssl-rustls) = %{version}

%description -n %{name}+ssl-rustls
This metapackage enables feature "ssl-rustls" for the Rust tiny_http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zeroize
Summary:        Low level HTTP server library - feature "zeroize"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zeroize-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/zeroize) = %{version}

%description -n %{name}+zeroize
This metapackage enables feature "zeroize" for the Rust tiny_http crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
