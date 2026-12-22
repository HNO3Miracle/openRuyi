# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name dbus-secret-service
%global full_version 4.1.0
%global pkgname dbus-secret-service-4

Name:           rust-dbus-secret-service-4
Version:        4.1.0
Release:        %autorelease
Summary:        Rust crate "dbus-secret-service"
License:        MIT OR Apache-2.0
URL:            https://github.com/brotskydotcom/dbus-secret-service
#!RemoteAsset:  sha256:708b509edf7889e53d7efb0ffadd994cc6c2345ccb62f55cfd6b0682165e4fa6
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(dbus-0.9/default) >= 0.9.0
Requires:       crate(zeroize-1/default) >= 1.8.0
Requires:       crate(zeroize-1/derive) >= 1.8.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "dbus-secret-service"

%package     -n %{name}+crypto-openssl
Summary:        Interface with Secret Service API over DBUS - feature "crypto-openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(fastrand-2/default) >= 2.3.0
Requires:       crate(num-0.4/default) >= 0.4.0
Requires:       crate(once-cell-1/default) >= 1.0.0
Requires:       crate(openssl-0.10/default) >= 0.10.55
Provides:       crate(%{pkgname}/crypto-openssl) = %{version}

%description -n %{name}+crypto-openssl
This metapackage enables feature "crypto-openssl" for the Rust dbus-secret-service crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+crypto-rust
Summary:        Interface with Secret Service API over DBUS - feature "crypto-rust"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aes-0.8/default) >= 0.8.0
Requires:       crate(block-padding-0.3/default) >= 0.3.0
Requires:       crate(block-padding-0.3/std) >= 0.3.0
Requires:       crate(cbc-0.1/alloc) >= 0.1.0
Requires:       crate(cbc-0.1/block-padding) >= 0.1.0
Requires:       crate(cbc-0.1/default) >= 0.1.0
Requires:       crate(fastrand-2/default) >= 2.3.0
Requires:       crate(hkdf-0.12/default) >= 0.12.0
Requires:       crate(num-0.4/default) >= 0.4.0
Requires:       crate(once-cell-1/default) >= 1.0.0
Requires:       crate(sha2-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/crypto-rust) = %{version}

%description -n %{name}+crypto-rust
This metapackage enables feature "crypto-rust" for the Rust dbus-secret-service crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+vendored
Summary:        Interface with Secret Service API over DBUS - feature "vendored"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(dbus-0.9/vendored) >= 0.9.0
Requires:       crate(openssl-0.10/vendored) >= 0.10.55
Provides:       crate(%{pkgname}/vendored) = %{version}

%description -n %{name}+vendored
This metapackage enables feature "vendored" for the Rust dbus-secret-service crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
