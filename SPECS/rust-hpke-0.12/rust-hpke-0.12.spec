# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name hpke
%global full_version 0.12.0
%global pkgname hpke-0.12

Name:           rust-hpke-0.12
Version:        0.12.0
Release:        %autorelease
Summary:        Rust crate "hpke"
License:        MIT OR Apache-2.0
URL:            https://github.com/rozbb/rust-hpke
#!RemoteAsset:  sha256:4917627a14198c3603282c5158b815ad5534795451d3c074b53cf3cee0960b11
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aead-0.5/default) >= 0.5.0
Requires:       crate(aes-gcm-0.10/default) >= 0.10.0
Requires:       crate(chacha20poly1305-0.10/default) >= 0.10.0
Requires:       crate(digest-0.10/default) >= 0.10.0
Requires:       crate(generic-array-0.14) >= 0.14.0
Requires:       crate(hkdf-0.12/default) >= 0.12.0
Requires:       crate(hmac-0.12/default) >= 0.12.0
Requires:       crate(rand-core-0.6) >= 0.6.0
Requires:       crate(sha2-0.10) >= 0.10.0
Requires:       crate(subtle-2) >= 2.6.0
Requires:       crate(zeroize-1/zeroize-derive) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "hpke"

%package     -n %{name}+default
Summary:        The HPKE hybrid encryption standard (RFC 9180) in pure Rust - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}/p256) = %{version}
Requires:       crate(%{pkgname}/x25519) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust hpke crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+p256
Summary:        The HPKE hybrid encryption standard (RFC 9180) in pure Rust - feature "p256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(p256-0.13/arithmetic) >= 0.13.0
Requires:       crate(p256-0.13/ecdh) >= 0.13.0
Provides:       crate(%{pkgname}/p256) = %{version}

%description -n %{name}+p256
This metapackage enables feature "p256" for the Rust hpke crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+p384
Summary:        The HPKE hybrid encryption standard (RFC 9180) in pure Rust - feature "p384"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(p384-0.13/arithmetic) >= 0.13.0
Requires:       crate(p384-0.13/ecdh) >= 0.13.0
Provides:       crate(%{pkgname}/p384) = %{version}

%description -n %{name}+p384
This metapackage enables feature "p384" for the Rust hpke crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+p521
Summary:        The HPKE hybrid encryption standard (RFC 9180) in pure Rust - feature "p521"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(p521-0.13/arithmetic) >= 0.13.0
Requires:       crate(p521-0.13/ecdh) >= 0.13.0
Provides:       crate(%{pkgname}/p521) = %{version}

%description -n %{name}+p521
This metapackage enables feature "p521" for the Rust hpke crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+x25519
Summary:        The HPKE hybrid encryption standard (RFC 9180) in pure Rust - feature "x25519"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(x25519-dalek-2/static-secrets) >= 2.0.0
Provides:       crate(%{pkgname}/x25519) = %{version}

%description -n %{name}+x25519
This metapackage enables feature "x25519" for the Rust hpke crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
