# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name secret-service
%global full_version 4.0.0
%global pkgname secret-service-4

Name:           rust-secret-service-4
Version:        4.0.0
Release:        %autorelease
Summary:        Rust crate "secret-service"
License:        MIT OR Apache-2.0
URL:            https://github.com/hwchen/secret-service-rs.git
#!RemoteAsset:  sha256:e4d35ad99a181be0a60ffcbe85d680d98f87bdc4d7644ade319b87076b9dbfd4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(futures-util-0.3/default) >= 0.3.0
Requires:       crate(generic-array-0.14/default) >= 0.14.0
Requires:       crate(num-0.4/default) >= 0.4.0
Requires:       crate(once-cell-1/default) >= 1.0.0
Requires:       crate(rand-0.8/default) >= 0.8.1
Requires:       crate(serde-1/default) >= 1.0.103
Requires:       crate(serde-1/derive) >= 1.0.103
Requires:       crate(zbus-4) >= 4.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "secret-service"

%package     -n %{name}+crypto-openssl
Summary:        Interface with Secret Service API - feature "crypto-openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(openssl-0.10/default) >= 0.10.40
Provides:       crate(%{pkgname}/crypto-openssl) = %{version}

%description -n %{name}+crypto-openssl
This metapackage enables feature "crypto-openssl" for the Rust secret-service crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+crypto-rust
Summary:        Interface with Secret Service API - feature "crypto-rust"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aes-0.8/default) >= 0.8.0
Requires:       crate(cbc-0.1/alloc) >= 0.1.0
Requires:       crate(cbc-0.1/block-padding) >= 0.1.0
Requires:       crate(cbc-0.1/default) >= 0.1.0
Requires:       crate(hkdf-0.12/default) >= 0.12.0
Requires:       crate(sha2-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/crypto-rust) = %{version}

%description -n %{name}+crypto-rust
This metapackage enables feature "crypto-rust" for the Rust secret-service crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-async-io-crypto-openssl
Summary:        Interface with Secret Service API - feature "rt-async-io-crypto-openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/crypto-openssl) = %{version}
Requires:       crate(zbus-4/async-io) >= 4.0.0
Provides:       crate(%{pkgname}/rt-async-io-crypto-openssl) = %{version}

%description -n %{name}+rt-async-io-crypto-openssl
This metapackage enables feature "rt-async-io-crypto-openssl" for the Rust secret-service crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-async-io-crypto-rust
Summary:        Interface with Secret Service API - feature "rt-async-io-crypto-rust"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/crypto-rust) = %{version}
Requires:       crate(zbus-4/async-io) >= 4.0.0
Provides:       crate(%{pkgname}/rt-async-io-crypto-rust) = %{version}

%description -n %{name}+rt-async-io-crypto-rust
This metapackage enables feature "rt-async-io-crypto-rust" for the Rust secret-service crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-tokio-crypto-openssl
Summary:        Interface with Secret Service API - feature "rt-tokio-crypto-openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/crypto-openssl) = %{version}
Requires:       crate(zbus-4/tokio) >= 4.0.0
Provides:       crate(%{pkgname}/rt-tokio-crypto-openssl) = %{version}

%description -n %{name}+rt-tokio-crypto-openssl
This metapackage enables feature "rt-tokio-crypto-openssl" for the Rust secret-service crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-tokio-crypto-rust
Summary:        Interface with Secret Service API - feature "rt-tokio-crypto-rust"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/crypto-rust) = %{version}
Requires:       crate(zbus-4/tokio) >= 4.0.0
Provides:       crate(%{pkgname}/rt-tokio-crypto-rust) = %{version}

%description -n %{name}+rt-tokio-crypto-rust
This metapackage enables feature "rt-tokio-crypto-rust" for the Rust secret-service crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
