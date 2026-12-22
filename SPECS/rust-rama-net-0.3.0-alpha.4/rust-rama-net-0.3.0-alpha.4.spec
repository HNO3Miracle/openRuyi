# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-net
%global full_version 0.3.0-alpha.4
%global pkgname rama-net-0.3.0-alpha.4

Name:           rust-rama-net-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-net"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:b28ee9e1e5d39264414b71f5c33e7fbb66b382c3fac456fe0daad39cf5509933
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(const-format-0.2/default) >= 0.2.0
Requires:       crate(flume-0.12/async) >= 0.12.0
Requires:       crate(flume-0.12/default) >= 0.12.0
Requires:       crate(ipnet-2/default) >= 2.11.0
Requires:       crate(itertools-0.14/default) >= 0.14.0
Requires:       crate(nom-8/default) >= 8.0.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(psl-2/default) >= 2.0.0
Requires:       crate(radix-trie-0.3/default) >= 0.3.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-macros-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(socket2-0.6/all) >= 0.6.0
Requires:       crate(socket2-0.6/default) >= 0.6.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/fs) >= 1.48.0
Requires:       crate(tokio-1/io-std) >= 1.48.0
Requires:       crate(tokio-1/io-util) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0
Requires:       crate(tokio-1/net) >= 1.48.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-net"

%package     -n %{name}+http
Summary:        Rama network types and utilities - feature "http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(hex-0.4/default) >= 0.4.0
Requires:       crate(md5-0.8/default) >= 0.8.0
Requires:       crate(rama-http-types-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(sha2-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/http) = %{version}

%description -n %{name}+http
This metapackage enables feature "http" for the Rust rama-net crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+opentelemetry
Summary:        Rama network types and utilities - feature "opentelemetry"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rama-core-0.3.0-alpha.4/opentelemetry) >= 0.3.0-alpha.4
Provides:       crate(%{pkgname}/opentelemetry) = %{version}

%description -n %{name}+opentelemetry
This metapackage enables feature "opentelemetry" for the Rust rama-net crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tls
Summary:        Rama network types and utilities - feature "tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(hex-0.4/default) >= 0.4.0
Requires:       crate(md5-0.8/default) >= 0.8.0
Requires:       crate(sha2-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/tls) = %{version}

%description -n %{name}+tls
This metapackage enables feature "tls" for the Rust rama-net crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+venndb
Summary:        Rama network types and utilities - feature "venndb"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(venndb-0.6/default) >= 0.6.0
Provides:       crate(%{pkgname}/venndb) = %{version}

%description -n %{name}+venndb
This metapackage enables feature "venndb" for the Rust rama-net crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
